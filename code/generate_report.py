from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn

# 创建文档
doc = Document()

# 设置默认样式字体
style = doc.styles['Normal']
font = style.font
font.name = 'SimSun'
font.size = Pt(10.5)
font._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

# 添加标题段落（不使用heading样式）
title = doc.add_paragraph()
title_run = title.add_run('【C - 基线模型章节素材（供E同学整合到报告第4章）】')
title_run.font.name = 'SimSun'
title_run.font.size = Pt(12)
title_run.bold = True
title_run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

doc.add_paragraph()

# 4. 基线模型训练
heading1 = doc.add_paragraph()
heading1_run = heading1.add_run('4. 基线模型训练')
heading1_run.font.name = 'SimSun'
heading1_run.font.size = Pt(14)
heading1_run.bold = True
heading1_run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

# 4.1 任务概述
heading2 = doc.add_paragraph()
heading2_run = heading2.add_run('4.1 任务概述')
heading2_run.font.name = 'SimSun'
heading2_run.font.size = Pt(12)
heading2_run.bold = True
heading2_run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

p = doc.add_paragraph()
run = p.add_run('本阶段基于B同学产出的特征工程结果，训练两个基线分类模型：')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

p = doc.add_paragraph()
run = p.add_run('- 逻辑回归（Logistic Regression）')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

p = doc.add_paragraph()
run = p.add_run('- 随机森林（Random Forest）')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

# 4.2 数据集信息
heading2 = doc.add_paragraph()
heading2_run = heading2.add_run('4.2 数据集信息')
heading2_run.font.name = 'SimSun'
heading2_run.font.size = Pt(12)
heading2_run.bold = True
heading2_run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

p = doc.add_paragraph()
run = p.add_run('训练数据来源：train_test_split.pkl（B同学产出）')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

p = doc.add_paragraph()
run = p.add_run('训练集：640,000 样本，41 个特征')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

p = doc.add_paragraph()
run = p.add_run('测试集：160,000 样本，41 个特征')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

p = doc.add_paragraph()
run = p.add_run('正样本比例：1.3%（数据不平衡）')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

# 4.3 模型设置
heading2 = doc.add_paragraph()
heading2_run = heading2.add_run('4.3 模型设置')
heading2_run.font.name = 'SimSun'
heading2_run.font.size = Pt(12)
heading2_run.bold = True
heading2_run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

p = doc.add_paragraph()
run = p.add_run('逻辑回归参数：')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

p = doc.add_paragraph()
run = p.add_run('- 正则化：L2')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

p = doc.add_paragraph()
run = p.add_run('- 类别权重：balanced（处理不平衡数据）')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

p = doc.add_paragraph()
run = p.add_run('- 最大迭代次数：1000')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

p = doc.add_paragraph()
run = p.add_run('随机森林参数：')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

p = doc.add_paragraph()
run = p.add_run('- 树数量：100')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

p = doc.add_paragraph()
run = p.add_run('- 最大深度：10')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

p = doc.add_paragraph()
run = p.add_run('- 类别权重：balanced（处理不平衡数据）')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

# 4.4 模型评估结果
heading2 = doc.add_paragraph()
heading2_run = heading2.add_run('4.4 模型评估结果')
heading2_run.font.name = 'SimSun'
heading2_run.font.size = Pt(12)
heading2_run.bold = True
heading2_run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

p = doc.add_paragraph()
run = p.add_run('在测试集上的评估指标如下：')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

# 添加表格
table = doc.add_table(rows=3, cols=6)
table.style = 'Table Grid'

# 表头
hdr_cells = table.rows[0].cells
hdr_cells[0].text = '模型'
hdr_cells[1].text = '准确率'
hdr_cells[2].text = '精确率'
hdr_cells[3].text = '召回率'
hdr_cells[4].text = 'F1分数'
hdr_cells[5].text = 'AUC'

# 设置表格字体
for row in table.rows:
    for cell in row.cells:
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.font.name = 'SimSun'
                run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

# 逻辑回归结果
row_cells = table.rows[1].cells
row_cells[0].text = '逻辑回归'
row_cells[1].text = '0.7784'
row_cells[2].text = '0.0437'
row_cells[3].text = '0.7533'
row_cells[4].text = '0.0826'
row_cells[5].text = '0.8367'

# 随机森林结果
row_cells = table.rows[2].cells
row_cells[0].text = '随机森林'
row_cells[1].text = '0.8426'
row_cells[2].text = '0.0629'
row_cells[3].text = '0.7830'
row_cells[4].text = '0.1164'
row_cells[5].text = '0.8980'

doc.add_paragraph()

p = doc.add_paragraph()
run = p.add_run('注：由于数据极度不平衡（正样本仅1.3%），精确率较低是预期现象。模型在AUC指标上表现较好，说明具有一定的分类能力。')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

# 4.5 输出文件
heading2 = doc.add_paragraph()
heading2_run = heading2.add_run('4.5 输出文件（供后续建模使用）')
heading2_run.font.name = 'SimSun'
heading2_run.font.size = Pt(12)
heading2_run.bold = True
heading2_run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

p = doc.add_paragraph()
run = p.add_run('rf_predictions.json：随机森林在测试集上的预测结果（包含真实标签、预测标签、预测概率）')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

p = doc.add_paragraph()
run = p.add_run('baseline_results.json：两个基线模型的完整评估结果（含混淆矩阵、特征重要性等）')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

p = doc.add_paragraph()
run = p.add_run('logistic_regression.pkl：训练好的逻辑回归模型')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

p = doc.add_paragraph()
run = p.add_run('random_forest.pkl：训练好的随机森林模型')
run.font.name = 'SimSun'
run._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

# 保存文档
doc.save('C_基线模型报告.docx')
print('报告已生成：C_基线模型报告.docx')
