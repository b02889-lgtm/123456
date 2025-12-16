import pandas as pd
import json
from datetime import datetime
import re

def parse_audit_log(file_path):
    """
    解析审计日志Excel文件并提取关键信息
    """
    try:
        # 读取Excel文件
        df = pd.read_excel(file_path)
        
        # 显示基本信息
        print(f"文件信息:")
        print(f"- 总行数: {len(df)}")
        print(f"- 总列数: {len(df.columns)}")
        print(f"- 列名: {list(df.columns)}")
        print("\n前5行数据预览:")
        print(df.head())
        
        # 提取关键信息
        audit_data = []
        
        for index, row in df.iterrows():
            record = {
                "序号": index + 1,
                "数据": {}
            }
            
            # 遍历所有列
            for col in df.columns:
                value = row[col]
                if pd.notna(value):  # 只处理非空值
                    record["数据"][str(col)] = str(value)
            
            audit_data.append(record)
        
        # 生成统计报告
        report = generate_audit_report(audit_data, df)
        
        return {
            "success": True,
            "total_records": len(audit_data),
            "columns": list(df.columns),
            "data": audit_data,
            "report": report
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

def generate_audit_report(audit_data, df):
    """
    生成审计日志分析报告
    """
    report = {
        "文件概览": {
            "总记录数": len(audit_data),
            "总字段数": len(df.columns),
            "字段列表": list(df.columns)
        },
        "数据统计": {},
        "时间分析": {},
        "操作类型统计": {},
        "用户活动统计": {}
    }
    
    # 分析各列的数据类型和统计信息
    for col in df.columns:
        if df[col].dtype == 'object':
            unique_count = df[col].nunique()
            report["数据统计"][col] = {
                "数据类型": "文本",
                "唯一值数量": unique_count,
                "非空记录数": df[col].count(),
                "样本值": df[col].dropna().head(3).tolist()
            }
        elif df[col].dtype in ['int64', 'float64']:
            report["数据统计"][col] = {
                "数据类型": "数值",
                "最小值": df[col].min(),
                "最大值": df[col].max(),
                "平均值": df[col].mean(),
                "非空记录数": df[col].count()
            }
        elif df[col].dtype == 'datetime64[ns]':
            report["数据统计"][col] = {
                "数据类型": "日期时间",
                "最早时间": df[col].min(),
                "最晚时间": df[col].max(),
                "非空记录数": df[col].count()
            }
    
    return report

def save_results(results, output_file="audit_log_analysis.json"):
    """
    保存分析结果到JSON文件
    """
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=2, default=str)
        print(f"\n分析结果已保存到: {output_file}")
        return True
    except Exception as e:
        print(f"保存文件时出错: {e}")
        return False

def main():
    """
    主函数
    """
    file_path = "C:/Users/test/Desktop/审计日志 (2).xlsx"
    
    print("开始解析审计日志文件...")
    print(f"文件路径: {file_path}")
    print("=" * 50)
    
    # 解析文件
    results = parse_audit_log(file_path)
    
    if results["success"]:
        print("\n✅ 文件解析成功!")
        print(f"📊 总记录数: {results['total_records']}")
        print(f"📋 字段数量: {len(results['columns'])}")
        
        # 显示报告摘要
        report = results["report"]
        print(f"\n📈 数据统计:")
        for field, stats in report["数据统计"].items():
            print(f"  - {field}: {stats}")
        
        # 保存结果
        save_results(results)
        
        # 生成CSV格式（可选）
        try:
            df = pd.read_excel(file_path)
            csv_output = "audit_log_data.csv"
            df.to_csv(csv_output, index=False, encoding='utf-8-sig')
            print(f"📄 CSV文件已导出: {csv_output}")
        except Exception as e:
            print(f"导出CSV时出错: {e}")
            
    else:
        print(f"\n❌ 文件解析失败: {results['error']}")

if __name__ == "__main__":
    main()