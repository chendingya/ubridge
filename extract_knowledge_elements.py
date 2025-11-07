#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
JSON Schema 知识元素抽取脚本
遍历 schemas 目录下的所有 JSON Schema 文件，抽取出核心的知识元素
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Any, Optional
from collections import defaultdict


class SchemaKnowledgeExtractor:
    """JSON Schema 知识元素抽取器"""
    
    def __init__(self, schemas_dir: str = "schemas"):
        """
        初始化抽取器
        
        Args:
            schemas_dir: schemas 目录路径
        """
        self.schemas_dir = Path(schemas_dir)
        self.extracted_knowledge = {}
        
    def load_schema_file(self, file_path: Path) -> Optional[Dict[str, Any]]:
        """
        加载 JSON Schema 文件
        
        Args:
            file_path: 文件路径
            
        Returns:
            解析后的 JSON 对象，如果加载失败返回 None
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, UnicodeDecodeError, IOError) as e:
            print(f"加载文件失败 {file_path}: {e}")
            return None
    
    def extract_basic_info(self, schema: Dict[str, Any]) -> Dict[str, Any]:
        """
        抽取基本信息
        
        Args:
            schema: JSON Schema 对象
            
        Returns:
            基本信息字典
        """
        basic_info = {
            'title': schema.get('title', ''),
            'description': schema.get('description', ''),
            '$id': schema.get('$id', ''),
            '$schema': schema.get('$schema', ''),
            'type': schema.get('type', '')
        }
        return {k: v for k, v in basic_info.items() if v}
    
    def extract_properties(self, schema: Dict[str, Any]) -> Dict[str, Any]:
        """
        抽取属性信息
        
        Args:
            schema: JSON Schema 对象
            
        Returns:
            属性信息字典
        """
        properties = schema.get('properties', {})
        extracted_props = {}
        
        for prop_name, prop_def in properties.items():
            prop_info = {
                'type': prop_def.get('type', ''),
                'description': prop_def.get('description', ''),
                'default': prop_def.get('default', ''),
                'enum': prop_def.get('enum', [])
            }
            
            # 如果属性是对象类型，递归抽取其属性
            if prop_def.get('type') == 'object' and 'properties' in prop_def:
                prop_info['properties'] = self.extract_properties(prop_def)
            
            # 如果属性是数组类型，尝试抽取项目信息
            if prop_def.get('type') == 'array' and 'items' in prop_def:
                prop_info['items'] = prop_def['items']
            
            # 移除空值
            prop_info = {k: v for k, v in prop_info.items() if v not in ['', [], {}]}
            extracted_props[prop_name] = prop_info
        
        return extracted_props
    
    def extract_constraints(self, schema: Dict[str, Any]) -> Dict[str, Any]:
        """
        抽取约束信息
        
        Args:
            schema: JSON Schema 对象
            
        Returns:
            约束信息字典
        """
        constraints = {
            'required': schema.get('required', []),
            'ignore': schema.get('ignore', [])
        }
        return {k: v for k, v in constraints.items() if v}
    
    def extract_events(self, schema: Dict[str, Any]) -> Dict[str, Any]:
        """
        抽取事件信息
        
        Args:
            schema: JSON Schema 对象
            
        Returns:
            事件信息字典
        """
        events = schema.get('events', {})
        if events:
            return events
        return {}
    
    def extract_data_types(self, schema: Dict[str, Any]) -> List[str]:
        """
        抽取所有使用的数据类型
        
        Args:
            schema: JSON Schema 对象
            
        Returns:
            数据类型列表
        """
        types = set()
        
        # 主类型
        main_type = schema.get('type')
        if main_type:
            types.add(main_type)
        
        # 属性类型
        properties = schema.get('properties', {})
        for prop_def in properties.values():
            prop_type = prop_def.get('type')
            if prop_type:
                types.add(prop_type)
        
        return sorted(list(types))
    
    def extract_component_categories(self) -> Dict[str, List[str]]:
        """
        根据文件名和内容分析组件分类
        
        Returns:
            组件分类字典
        """
        categories = {
            'input_components': [],      # 输入组件
            'display_components': [],     # 显示组件
            'layout_components': [],      # 布局组件
            'data_components': [],        # 数据组件
            'container_components': [],    # 容器组件
            'editor_components': [],      # 编辑器组件
            'other_components': []        # 其他组件
        }
        
        for file_path in self.schemas_dir.glob("*.schema.json"):
            schema = self.load_schema_file(file_path)
            if not schema:
                continue
                
            component_name = schema.get('title', file_path.stem)
            
            # 根据组件名称和描述进行分类
            name_lower = component_name.lower()
            desc_lower = schema.get('description', '').lower()
            
            if any(keyword in name_lower or keyword in desc_lower for keyword in 
                   ['button', 'input', 'text', 'number', 'date', 'time', 'checkbox', 'radio']):
                categories['input_components'].append(component_name)
            elif any(keyword in name_lower or keyword in desc_lower for keyword in 
                     ['grid', 'list', 'tree', 'table', 'view']):
                categories['data_components'].append(component_name)
            elif any(keyword in name_lower or keyword in desc_lower for keyword in 
                     ['layout', 'splitter', 'tab', 'section', 'group']):
                categories['layout_components'].append(component_name)
            elif any(keyword in name_lower or keyword in desc_lower for keyword in 
                     ['container', 'drawer', 'fieldset']):
                categories['container_components'].append(component_name)
            elif any(keyword in name_lower or keyword in desc_lower for keyword in 
                     ['editor', 'schema', 'expression']):
                categories['editor_components'].append(component_name)
            else:
                categories['other_components'].append(component_name)
        
        return {k: sorted(v) for k, v in categories.items() if v}
    
    def extract_schema_knowledge(self, schema: Dict[str, Any], file_name: str) -> Dict[str, Any]:
        """
        抽取单个 Schema 的知识元素
        
        Args:
            schema: JSON Schema 对象
            file_name: 文件名
            
        Returns:
            知识元素字典
        """
        knowledge = {
            'file_name': file_name,
            'basic_info': self.extract_basic_info(schema),
            'properties': self.extract_properties(schema),
            'constraints': self.extract_constraints(schema),
            'events': self.extract_events(schema),
            'data_types': self.extract_data_types(schema),
            'property_count': len(schema.get('properties', {})),
            'required_count': len(schema.get('required', [])),
            'has_events': bool(self.extract_events(schema))
        }
        
        return knowledge
    
    def generate_knowledge_records(self, schema: Dict[str, Any], file_name: str) -> List[Dict[str, Any]]:
        """
        生成结构化的知识记录（带元数据）
        
        Args:
            schema: JSON Schema 对象
            file_name: 文件名
            
        Returns:
            知识记录列表
        """
        records = []
        component_name = schema.get('title', file_name.replace('.schema.json', ''))
        file_stem = file_name.replace('.schema.json', '')
        
        # 1. 组件实体记录
        entity_id = f"{file_stem}_entity"
        entity_content = f"组件：{component_name}，类型：{schema.get('type', 'object')}，描述：{schema.get('description', '')}"
        
        entity_record = {
            "id": entity_id,
            "content": entity_content,
            "metadata": {
                "source_file": file_name,
                "modeling_level": "实体",
                "ubml_type": component_name,
                "json_path": "$",
                "component_category": self._classify_component(component_name, schema.get('description', '')),
                "schema_version": schema.get('$schema', ''),
                "schema_id": schema.get('$id', '')
            }
        }
        records.append(entity_record)
        
        # 2. 属性记录
        properties = schema.get('properties', {})
        for prop_name, prop_def in properties.items():
            prop_id = f"{file_stem}_attr_{prop_name}"
            prop_type = prop_def.get('type', 'unknown')
            prop_desc = prop_def.get('description', '')
            prop_default = prop_def.get('default', '')
            
            # 构建属性内容
            prop_content_parts = [
                f"属性：{prop_name}",
                f"类型：{prop_type}",
                f"所属组件：{component_name}"
            ]
            
            if prop_desc:
                prop_content_parts.append(f"描述：{prop_desc}")
            if prop_default != '':
                prop_content_parts.append(f"默认值：{prop_default}")
            
            # 处理枚举值
            if 'enum' in prop_def and prop_def['enum']:
                enum_values = ', '.join(str(v) for v in prop_def['enum'])
                prop_content_parts.append(f"枚举值：{enum_values}")
            
            prop_content = '，'.join(prop_content_parts) + '。'
            
            prop_record = {
                "id": prop_id,
                "content": prop_content,
                "metadata": {
                    "source_file": file_name,
                    "modeling_level": "属性",
                    "parent_entity": component_name,
                    "json_path": f"$.properties.{prop_name}",
                    "data_type": prop_type,
                    "is_required": prop_name in schema.get('required', []),
                    "has_default": prop_default != '',
                    "has_enum": 'enum' in prop_def and bool(prop_def['enum'])
                }
            }
            records.append(prop_record)
            
            # 3. 嵌套属性记录（递归处理）
            if prop_type == 'object' and 'properties' in prop_def:
                nested_records = self._extract_nested_properties(
                    prop_def['properties'], file_name, component_name, 
                    f"$.properties.{prop_name}.properties", prop_name
                )
                records.extend(nested_records)
        
        # 4. 约束记录
        constraints = self.extract_constraints(schema)
        if constraints.get('required'):
            constraint_id = f"{file_stem}_constraint_required"
            constraint_content = f"组件 {component_name} 的必需属性：{', '.join(constraints['required'])}"
            
            constraint_record = {
                "id": constraint_id,
                "content": constraint_content,
                "metadata": {
                    "source_file": file_name,
                    "modeling_level": "约束",
                    "parent_entity": component_name,
                    "json_path": "$.required",
                    "constraint_type": "required",
                    "required_count": len(constraints['required'])
                }
            }
            records.append(constraint_record)
        
        if constraints.get('ignore'):
            constraint_id = f"{file_stem}_constraint_ignore"
            constraint_content = f"组件 {component_name} 的忽略属性：{', '.join(constraints['ignore'])}"
            
            constraint_record = {
                "id": constraint_id,
                "content": constraint_content,
                "metadata": {
                    "source_file": file_name,
                    "modeling_level": "约束",
                    "parent_entity": component_name,
                    "json_path": "$.ignore",
                    "constraint_type": "ignore",
                    "ignore_count": len(constraints['ignore'])
                }
            }
            records.append(constraint_record)
        
        # 5. 事件记录
        events = self.extract_events(schema)
        if events:
            for event_name, event_desc in events.items():
                event_id = f"{file_stem}_event_{event_name}"
                event_content = f"组件 {component_name} 的事件：{event_name}，描述：{event_desc}"
                
                event_record = {
                    "id": event_id,
                    "content": event_content,
                    "metadata": {
                        "source_file": file_name,
                        "modeling_level": "事件",
                        "parent_entity": component_name,
                        "json_path": f"$.events.{event_name}",
                        "event_name": event_name
                    }
                }
                records.append(event_record)
        
        return records
    
    def _extract_nested_properties(self, properties: Dict[str, Any], file_name: str, 
                                 component_name: str, base_path: str, parent_prop: str) -> List[Dict[str, Any]]:
        """
        递归提取嵌套属性
        
        Args:
            properties: 属性字典
            file_name: 文件名
            component_name: 组件名
            base_path: JSON路径前缀
            parent_prop: 父属性名
            
        Returns:
            嵌套属性记录列表
        """
        records = []
        file_stem = file_name.replace('.schema.json', '')
        
        for prop_name, prop_def in properties.items():
            prop_id = f"{file_stem}_attr_{parent_prop}_{prop_name}"
            prop_type = prop_def.get('type', 'unknown')
            prop_desc = prop_def.get('description', '')
            prop_default = prop_def.get('default', '')
            
            # 构建嵌套属性内容
            prop_content_parts = [
                f"嵌套属性：{prop_name}",
                f"类型：{prop_type}",
                f"所属组件：{component_name}",
                f"父属性：{parent_prop}"
            ]
            
            if prop_desc:
                prop_content_parts.append(f"描述：{prop_desc}")
            if prop_default != '':
                prop_content_parts.append(f"默认值：{prop_default}")
            
            prop_content = '，'.join(prop_content_parts) + '。'
            
            prop_record = {
                "id": prop_id,
                "content": prop_content,
                "metadata": {
                    "source_file": file_name,
                    "modeling_level": "嵌套属性",
                    "parent_entity": component_name,
                    "parent_property": parent_prop,
                    "json_path": f"{base_path}.{prop_name}",
                    "data_type": prop_type,
                    "is_required": False,  # 嵌套属性通常不在顶层required中
                    "has_default": prop_default != '',
                    "nesting_level": base_path.count('.properties')
                }
            }
            records.append(prop_record)
            
            # 继续递归处理更深层的嵌套
            if prop_type == 'object' and 'properties' in prop_def:
                nested_records = self._extract_nested_properties(
                    prop_def['properties'], file_name, component_name,
                    f"{base_path}.{prop_name}.properties", f"{parent_prop}_{prop_name}"
                )
                records.extend(nested_records)
        
        return records
    
    def _classify_component(self, component_name: str, description: str) -> str:
        """
        分类组件类型
        
        Args:
            component_name: 组件名称
            description: 组件描述
            
        Returns:
            组件分类
        """
        name_lower = component_name.lower()
        desc_lower = description.lower()
        
        if any(keyword in name_lower or keyword in desc_lower for keyword in 
               ['button', 'input', 'text', 'number', 'date', 'time', 'checkbox', 'radio']):
            return 'input_components'
        elif any(keyword in name_lower or keyword in desc_lower for keyword in 
                 ['grid', 'list', 'tree', 'table', 'view']):
            return 'data_components'
        elif any(keyword in name_lower or keyword in desc_lower for keyword in 
                 ['layout', 'splitter', 'tab', 'section', 'group']):
            return 'layout_components'
        elif any(keyword in name_lower or keyword in desc_lower for keyword in 
                 ['container', 'drawer', 'fieldset']):
            return 'container_components'
        elif any(keyword in name_lower or keyword in desc_lower for keyword in 
                 ['editor', 'schema', 'expression']):
            return 'editor_components'
        else:
            return 'other_components'
    
    def process_all_schemas(self) -> Dict[str, Any]:
        """
        处理所有 Schema 文件
        
        Returns:
            完整的知识库
        """
        print(f"开始处理目录: {self.schemas_dir}")
        
        all_knowledge = {
            'summary': {
                'total_schemas': 0,
                'total_properties': 0,
                'total_events': 0,
                'data_types_used': set(),
                'component_categories': {}
            },
            'schemas': {},
            'statistics': {}
        }
        
        # 处理每个 Schema 文件
        for file_path in self.schemas_dir.glob("*.schema.json"):
            print(f"处理文件: {file_path.name}")
            
            schema = self.load_schema_file(file_path)
            if not schema:
                continue
            
            knowledge = self.extract_schema_knowledge(schema, file_path.name)
            all_knowledge['schemas'][file_path.stem] = knowledge
            
            # 更新统计信息
            all_knowledge['summary']['total_schemas'] += 1
            all_knowledge['summary']['total_properties'] += knowledge['property_count']
            if knowledge['has_events']:
                all_knowledge['summary']['total_events'] += 1
            all_knowledge['summary']['data_types_used'].update(knowledge['data_types'])
        
        # 转换 set 为 list
        all_knowledge['summary']['data_types_used'] = sorted(list(all_knowledge['summary']['data_types_used']))
        
        # 添加组件分类
        all_knowledge['summary']['component_categories'] = self.extract_component_categories()
        
        # 生成详细统计
        all_knowledge['statistics'] = self.generate_statistics(all_knowledge['schemas'])
        
        return all_knowledge
    
    def generate_statistics(self, schemas: Dict[str, Any]) -> Dict[str, Any]:
        """
        生成统计信息
        
        Args:
            schemas: 所有 Schema 的知识库
            
        Returns:
            统计信息字典
        """
        stats = {
            'most_common_properties': defaultdict(int),
            'property_types_distribution': defaultdict(int),
            'components_with_events': [],
            'components_by_complexity': {
                'simple': [],      # 属性数 <= 5
                'medium': [],      # 属性数 6-15
                'complex': []      # 属性数 > 15
            }
        }
        
        for schema_name, knowledge in schemas.items():
            # 统计属性复杂度
            prop_count = knowledge['property_count']
            if prop_count <= 5:
                stats['components_by_complexity']['simple'].append(schema_name)
            elif prop_count <= 15:
                stats['components_by_complexity']['medium'].append(schema_name)
            else:
                stats['components_by_complexity']['complex'].append(schema_name)
            
            # 统计有事件的组件
            if knowledge['has_events']:
                stats['components_with_events'].append(schema_name)
            
            # 统计常见属性
            for prop_name in knowledge['properties'].keys():
                stats['most_common_properties'][prop_name] += 1
            
            # 统计属性类型分布
            for prop_info in knowledge['properties'].values():
                prop_type = prop_info.get('type', 'unknown')
                stats['property_types_distribution'][prop_type] += 1
        
        # 排序并限制数量
        stats['most_common_properties'] = dict(
            sorted(stats['most_common_properties'].items(), key=lambda x: x[1], reverse=True)[:20]
        )
        stats['property_types_distribution'] = dict(
            sorted(stats['property_types_distribution'].items(), key=lambda x: x[1], reverse=True)
        )
        
        return stats
    
    def generate_all_knowledge_records(self) -> List[Dict[str, Any]]:
        """
        生成所有 Schema 文件的结构化知识记录
        
        Returns:
            完整的知识记录列表
        """
        print(f"开始生成结构化知识记录...")
        all_records = []
        
        # 处理每个 Schema 文件
        for file_path in self.schemas_dir.glob("*.schema.json"):
            print(f"处理文件: {file_path.name}")
            
            schema = self.load_schema_file(file_path)
            if not schema:
                continue
            
            # 生成该文件的知识记录
            records = self.generate_knowledge_records(schema, file_path.name)
            all_records.extend(records)
        
        return all_records
    
    def save_knowledge_records(self, records: List[Dict[str, Any]], output_file: str = "knowledge_records.json"):
        """
        保存结构化知识记录到文件
        
        Args:
            records: 知识记录列表
            output_file: 输出文件名
        """
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(records, f, ensure_ascii=False, indent=2)
            print(f"结构化知识记录已保存到: {output_file}")
        except IOError as e:
            print(f"保存文件失败: {e}")
    
    def save_knowledge_base(self, knowledge: Dict[str, Any], output_file: str = "schema_knowledge_base.json"):
        """
        保存知识库到文件
        
        Args:
            knowledge: 知识库数据
            output_file: 输出文件名
        """
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(knowledge, f, ensure_ascii=False, indent=2)
            print(f"知识库已保存到: {output_file}")
        except IOError as e:
            print(f"保存文件失败: {e}")
    
    def print_summary(self, knowledge: Dict[str, Any]):
        """
        打印知识库摘要
        
        Args:
            knowledge: 知识库数据
        """
        summary = knowledge['summary']
        stats = knowledge['statistics']
        
        print("\n" + "="*60)
        print("JSON Schema 知识库抽取摘要")
        print("="*60)
        
        print(f"总 Schema 数量: {summary['total_schemas']}")
        print(f"总属性数量: {summary['total_properties']}")
        print(f"包含事件的组件数: {summary['total_events']}")
        print(f"使用的数据类型: {', '.join(summary['data_types_used'])}")
        
        print("\n组件分类:")
        for category, components in summary['component_categories'].items():
            print(f"  {category}: {len(components)} 个组件")
        
        print("\n组件复杂度分布:")
        for complexity, components in stats['components_by_complexity'].items():
            print(f"  {complexity}: {len(components)} 个组件")
        
        print("\n最常见属性 (前10):")
        for prop, count in list(stats['most_common_properties'].items())[:10]:
            print(f"  {prop}: {count} 次")
        
        print("\n属性类型分布:")
        for prop_type, count in stats['property_types_distribution'].items():
            print(f"  {prop_type}: {count} 次")


def main():
    """主函数"""
    # 创建抽取器实例
    extractor = SchemaKnowledgeExtractor()
    
    # 检查 schemas 目录是否存在
    if not extractor.schemas_dir.exists():
        print(f"错误: schemas 目录不存在: {extractor.schemas_dir}")
        return
    
    # 生成结构化知识记录
    print("="*60)
    print("生成结构化知识记录（带元数据）")
    print("="*60)
    
    knowledge_records = extractor.generate_all_knowledge_records()
    
    # 保存结构化知识记录
    extractor.save_knowledge_records(knowledge_records)
    
    # 生成统计信息
    print(f"\n结构化知识记录统计:")
    print(f"总记录数: {len(knowledge_records)}")
    
    # 按建模级别统计
    modeling_stats = {}
    for record in knowledge_records:
        level = record['metadata']['modeling_level']
        modeling_stats[level] = modeling_stats.get(level, 0) + 1
    
    print("按建模级别分布:")
    for level, count in modeling_stats.items():
        print(f"  {level}: {count} 条记录")
    
    # 显示前几条记录示例
    print(f"\n前5条知识记录示例:")
    for i, record in enumerate(knowledge_records[:5]):
        print(f"\n{i+1}. ID: {record['id']}")
        print(f"   内容: {record['content'][:100]}...")
        print(f"   建模级别: {record['metadata']['modeling_level']}")
        print(f"   来源文件: {record['metadata']['source_file']}")
        print(f"   JSON路径: {record['metadata']['json_path']}")
    
    # 同时生成传统格式的知识库（用于对比）
    print(f"\n" + "="*60)
    print("生成传统格式知识库")
    print("="*60)
    
    knowledge_base = extractor.process_all_schemas()
    extractor.save_knowledge_base(knowledge_base)
    extractor.print_summary(knowledge_base)
    
    print(f"\n文件输出:")
    print(f"- 结构化知识记录: knowledge_records.json")
    print(f"- 传统知识库: schema_knowledge_base.json")
    print(f"- 分析报告: knowledge_analysis_report.md")


if __name__ == "__main__":
    main()
