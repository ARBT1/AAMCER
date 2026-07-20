CREATE INDEX alloy_name IF NOT EXISTS FOR (a:Alloy) ON (a.name);;
CREATE INDEX element_name IF NOT EXISTS FOR (e:Element) ON (e.name);;
CREATE INDEX test_name IF NOT EXISTS FOR (t:Test) ON (t.name);;
MERGE (s:Element {name: 'P'})
MERGE (o:Alloy {name: 'Al-Si18合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Parameter {name: '变质时间'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Element {name: 'P盐'})
MERGE (o:Alloy {name: 'Al-Si18合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Alloy {name: 'Al-Si18合金'})
MERGE (o:Test {name: '显微组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-Si18合金'})
MERGE (o:Test {name: '金相组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: 'P盐'})
MERGE (o:Alloy {name: 'Al-Si18合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Element {name: 'P盐'})
MERGE (o:Value {name: '1.0%'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Element {name: 'P盐'})
MERGE (o:Alloy {name: 'Al-Si18合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Parameter {name: '变质时间'})
MERGE (o:Value {name: '15min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '结果表明'})
MERGE (o:Parameter {name: '变质时间'})
MERGE (s)-[:EXPERIMENT_RESULT]->(o);
MERGE (s:Value {name: '99.9%'})
MERGE (o:Entity {name: '铝'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Entity {name: '铝'})
MERGE (o:Alloy {name: 'Al-Si18合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Element {name: 'P盐'})
MERGE (o:Alloy {name: 'Al-Si18合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Value {name: '0.5%'})
MERGE (o:Element {name: 'P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.8%'})
MERGE (o:Element {name: 'P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '1.0%'})
MERGE (o:Element {name: 'P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '(740±5)℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '预热'})
MERGE (o:Value {name: '300℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Element {name: 'P盐'})
MERGE (o:Alloy {name: 'Al-Si18合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Element {name: 'P盐'})
MERGE (o:Alloy {name: 'Al-Si18合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Alloy {name: 'Al-Si18合金'})
MERGE (o:Test {name: '显微组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Parameter {name: '变质时间'})
MERGE (o:Value {name: '15min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Element {name: 'P盐'})
MERGE (o:Alloy {name: 'Al-Si18合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Value {name: '1.0%'})
MERGE (o:Element {name: 'P盐'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Element {name: 'P盐'})
MERGE (o:Alloy {name: 'Al-Si18合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Value {name: '1.0%'})
MERGE (o:Element {name: 'P盐'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Element {name: 'P盐'})
MERGE (o:Alloy {name: 'Al-Si18合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Test {name: '金相组织'})
MERGE (o:Entity {name: '图2'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Element {name: 'P盐'})
MERGE (o:Alloy {name: 'Al-Si18合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Value {name: '1.0%'})
MERGE (o:Element {name: 'P盐'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Element {name: 'P盐'})
MERGE (o:Alloy {name: 'Al-Si18合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Test {name: '金相组织'})
MERGE (o:Entity {name: '图3'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Value {name: '1.0%'})
MERGE (o:Element {name: 'P盐'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Test {name: '金相组织'})
MERGE (o:Parameter {name: '变质时间'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Element {name: 'P盐'})
MERGE (o:Alloy {name: 'Al-Si18合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Entity {name: '过冷度'})
MERGE (o:Value {name: '7.66℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '1.0%'})
MERGE (o:Element {name: 'P盐'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Element {name: 'P盐'})
MERGE (o:Alloy {name: 'Al-Si18合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Element {name: 'P盐'})
MERGE (o:Alloy {name: 'Al-Si18合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Element {name: 'P盐'})
MERGE (o:Alloy {name: 'Al-Si18合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Alloy {name: 'Al-Si18合金'})
MERGE (o:Test {name: '显微组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-20%Si合金'})
MERGE (o:Test {name: '组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Parameter {name: '加热'})
MERGE (o:Value {name: '590℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '20%'})
MERGE (o:Entity {name: '硅'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Parameter {name: '加热'})
MERGE (o:Value {name: '680℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热'})
MERGE (o:Value {name: '1000℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '0.5%'})
MERGE (o:Entity {name: 'HF'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Test {name: '金相组织'})
MERGE (o:Entity {name: '图1'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Parameter {name: '加热'})
MERGE (o:Value {name: '595℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '20min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热'})
MERGE (o:Value {name: '1000℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '20min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Alloy {name: 'Al-20%Si合金'})
MERGE (o:Test {name: '金相组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Parameter {name: '液相线温度'})
MERGE (o:Value {name: '684℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '固相线温度'})
MERGE (o:Value {name: '577℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '610℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '600℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '590℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '590℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '600℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '610℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温时间'})
MERGE (o:Value {name: '5min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Test {name: '金相图片'})
MERGE (o:Entity {name: '图2'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Alloy {name: 'Al-20%Si合金'})
MERGE (o:Test {name: '金相图片'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Parameter {name: '加热温度'})
MERGE (o:Value {name: '600℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Parameter {name: '加热温度'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图2（b）'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Parameter {name: '加热温度'})
MERGE (o:Value {name: '610℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图2（c）'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Parameter {name: '加热温度'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '5min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热'})
MERGE (o:Value {name: '610℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '20%'})
MERGE (o:Element {name: 'Si'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Entity {name: '99.70％'})
MERGE (o:Entity {name: '铝锭'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '99.66%'})
MERGE (o:Entity {name: '硅'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Entity {name: '炉温'})
MERGE (o:Value {name: '750℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '20min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '升温'})
MERGE (o:Value {name: '800℃~1100℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '过热温度'})
MERGE (o:Value {name: '800℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '过热温度'})
MERGE (o:Value {name: '900℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '过热温度'})
MERGE (o:Value {name: '1000℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '过热温度'})
MERGE (o:Value {name: '1100℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '15min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '10%'})
MERGE (o:Element {name: 'Si'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '30%'})
MERGE (o:Element {name: 'Si'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '20%'})
MERGE (o:Element {name: 'Si'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Entity {name: '升温'})
MERGE (o:Value {name: '900℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '降温'})
MERGE (o:Value {name: '586℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '20min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '15min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '0.5％'})
MERGE (o:Entity {name: 'HF'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图１'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Test {name: '金相组织'})
MERGE (o:Entity {name: '图1(a)'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Test {name: '金相组织'})
MERGE (o:Entity {name: '图1(b)'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Alloy {name: 'Al-10%Si'})
MERGE (o:Test {name: '金相组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-30%Si'})
MERGE (o:Test {name: '金相组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-20%Si合金'})
MERGE (o:Test {name: '显微组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图1(c)'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图2'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Alloy {name: 'Al-30%Si'})
MERGE (o:Test {name: '显微组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图3'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Alloy {name: 'Al-20%Si合金'})
MERGE (o:Test {name: '显微组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '过热'})
MERGE (o:Value {name: '900℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '15min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '过热'})
MERGE (o:Value {name: '900℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '过热'})
MERGE (o:Value {name: '900℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '过热温度'})
MERGE (o:Value {name: '900℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '过热'})
MERGE (o:Value {name: '830℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温时间'})
MERGE (o:Value {name: '100min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '过热'})
MERGE (o:Value {name: '830℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '100min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温时间'})
MERGE (o:Entity {name: '200分钟'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '100min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Element {name: 'Al'})
MERGE (o:Alloy {name: 'Al-30%Si'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '30~50min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '尺寸粗化速率常数K'})
MERGE (o:Parameter {name: '加热温度'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Entity {name: 'K值'})
MERGE (o:Value {name: '23.83~38.88μm3/s'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: 'K值'})
MERGE (o:Parameter {name: '加热温度'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Entity {name: 'K值'})
MERGE (o:Value {name: '10.91~19.87μm3/s'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '铝'})
MERGE (o:Alloy {name: 'Al-25%Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Entity {name: '硅'})
MERGE (o:Alloy {name: 'Al-25%Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Entity {name: '预热'})
MERGE (o:Value {name: '500℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '升温'})
MERGE (o:Value {name: '850℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '30min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '静置'})
MERGE (o:Value {name: '3min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热温度'})
MERGE (o:Entity {name: '580'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热温度'})
MERGE (o:Entity {name: '590'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热温度'})
MERGE (o:Entity {name: '600'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热温度'})
MERGE (o:Value {name: '610℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热速度'})
MERGE (o:Value {name: '20℃/min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温时间'})
MERGE (o:Value {name: '5~90min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '0.5%'})
MERGE (o:Entity {name: 'HF'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Alloy {name: 'Al-25%Si合金'})
MERGE (o:Test {name: '铸态组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '铸态组织'})
MERGE (o:Entity {name: '图1'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Test {name: '凝固组织'})
MERGE (o:Entity {name: '图1(a)'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Test {name: '凝固组织'})
MERGE (o:Entity {name: '图1(b)'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Parameter {name: '加热'})
MERGE (o:Entity {name: '580'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热'})
MERGE (o:Entity {name: '590'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热'})
MERGE (o:Value {name: '600℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热温度'})
MERGE (o:Value {name: '580℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '5min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保湿时间'})
MERGE (o:Value {name: '30min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Test {name: '水淬组织'})
MERGE (o:Entity {name: '图5'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Parameter {name: '加热'})
MERGE (o:Value {name: '580℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '30min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Entity {name: '10'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '10min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '30min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热温度'})
MERGE (o:Entity {name: '590'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热温度'})
MERGE (o:Value {name: '600℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热'})
MERGE (o:Value {name: '580℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热温度'})
MERGE (o:Value {name: '610℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '时间'})
MERGE (o:Value {name: '50min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热温度'})
MERGE (o:Entity {name: '590'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热温度'})
MERGE (o:Value {name: '610℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温时间'})
MERGE (o:Value {name: '20min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温时间'})
MERGE (o:Value {name: '60min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '610℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '时间'})
MERGE (o:Value {name: '30min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热温度'})
MERGE (o:Entity {name: '590'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热温度'})
MERGE (o:Value {name: '600℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '时间'})
MERGE (o:Value {name: '20min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Alloy {name: 'Al-25%Si合金'})
MERGE (o:Entity {name: '熔铸法'})
MERGE (s)-[:ALLOY_EXPERIMENT]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '30~50min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: 'K'})
MERGE (o:Value {name: '23.83~38.88μm3/s'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: 'K'})
MERGE (o:Value {name: '10.91~19.87μm3/s'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Parameter {name: '搅拌温度'})
MERGE (o:Value {name: '700～720℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '590～680℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Element {name: 'Si相'})
MERGE (s)-[:TEST_PHASE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '30min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Alloy {name: 'Al-Si合金'})
MERGE (o:Test {name: '显微组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Parameter {name: '温度'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Parameter {name: '加热'})
MERGE (o:Value {name: '590～680℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '30min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Alloy {name: '合金组织'})
MERGE (o:Parameter {name: '搅拌速度'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Alloy {name: '合金组织'})
MERGE (o:Parameter {name: '搅拌时间'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Alloy {name: '合金组织'})
MERGE (o:Parameter {name: '熔体温度'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '700～720℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '搅拌速度'})
MERGE (o:Value {name: '2000r/min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '搅拌时间'})
MERGE (o:Value {name: '3～4min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '640±3℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温时间'})
MERGE (o:Value {name: '10min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温时间'})
MERGE (o:Value {name: '15min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Parameter {name: '保温时间'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图1b'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Parameter {name: '保温时间'})
MERGE (o:Value {name: '15min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Alloy {name: 'Al-23%Si'})
MERGE (o:Test {name: '微观组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '微观组织'})
MERGE (o:Entity {name: '图2a'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Alloy {name: 'Al-Si合金'})
MERGE (o:Test {name: '显微组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图2b'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图3'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Alloy {name: 'Al-Si合金'})
MERGE (o:Test {name: '显微组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-Si合金'})
MERGE (o:Test {name: '显微组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图4'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Entity {name: '590'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Entity {name: '620'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Entity {name: '650'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '680℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温时间'})
MERGE (o:Value {name: '30min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Alloy {name: 'Al-Si合金'})
MERGE (o:Alloy {name: '合金组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: '合金组织'})
MERGE (o:Entity {name: '图5'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Alloy {name: '合金组织'})
MERGE (o:Parameter {name: '保温时间'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图5a'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图3'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Parameter {name: '保温温度'})
MERGE (o:Value {name: '680℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '620℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '30min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '30min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '搅拌时间'})
MERGE (o:Value {name: '3～4min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '搅拌温度'})
MERGE (o:Value {name: '700～720℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温温度'})
MERGE (o:Value {name: '590℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '气雾化法'})
MERGE (o:Parameter {name: '加热温度'})
MERGE (s)-[:EXPERIMENT_PARAMETER]->(o);
MERGE (s:Entity {name: '气雾化法'})
MERGE (o:Parameter {name: '保温时间'})
MERGE (s)-[:EXPERIMENT_PARAMETER]->(o);
MERGE (s:Parameter {name: '气体压力'})
MERGE (o:Element {name: '0．9MPa'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '雾化温度'})
MERGE (o:Value {name: '880℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Entity {name: '1h'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Entity {name: '2h'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Test {name: '组织'})
MERGE (o:Entity {name: '图3'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Entity {name: '2h'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Parameter {name: '加热温度'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Alloy {name: 'Al-20Si-5Fe合金'})
MERGE (o:Test {name: '显微组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Element {name: 'β-Si相'})
MERGE (s)-[:TEST_PHASE]->(o);
MERGE (s:Parameter {name: '加热'})
MERGE (o:Value {name: '510℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Entity {name: '2h'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热'})
MERGE (o:Entity {name: '490'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Parameter {name: '温度'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Entity {name: '2h'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Test {name: '组织'})
MERGE (o:Entity {name: '图6'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Entity {name: '1h'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Entity {name: '2h'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Entity {name: '4h'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Entity {name: '2h'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Entity {name: '3h'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温时间'})
MERGE (o:Entity {name: '3h'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温时间'})
MERGE (o:Entity {name: '2～2．5h'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Alloy {name: 'Al-20%Si合金'})
MERGE (o:Test {name: '凝固组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '凝固组织'})
MERGE (o:Parameter {name: '熔体温度'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Alloy {name: 'Al-20%Si'})
MERGE (o:Test {name: '凝固组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Value {name: '0.4%'})
MERGE (o:Element {name: 'Cu-10%P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Entity {name: '过热'})
MERGE (o:Value {name: '900℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '99.70%'})
MERGE (o:Entity {name: '铝锭'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '99.66%'})
MERGE (o:Entity {name: '结晶硅'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Parameter {name: '加热'})
MERGE (o:Value {name: '750℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热'})
MERGE (o:Value {name: '900℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '降温'})
MERGE (o:Value {name: '580℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '30min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '15min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '熔体温度'})
MERGE (o:Value {name: '730℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '熔体温度'})
MERGE (o:Value {name: '580℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '10min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '熔体温度'})
MERGE (o:Value {name: '760℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '0.4%'})
MERGE (o:Element {name: 'Cu-10%P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Parameter {name: '熔体温度'})
MERGE (o:Value {name: '900℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '15min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Entity {name: '800'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Entity {name: '900'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '1000℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '0.5%'})
MERGE (o:Entity {name: 'HF'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图1'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Alloy {name: 'Al-20%Si合金'})
MERGE (o:Test {name: '凝固组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '凝固组织'})
MERGE (o:Entity {name: '图1(c)'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '900℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Test {name: '凝固组织'})
MERGE (o:Entity {name: '图3'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Alloy {name: 'Al-20%Si合金'})
MERGE (o:Test {name: '凝固组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '15min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热'})
MERGE (o:Value {name: '900℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '加热'})
MERGE (o:Value {name: '900℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '固相线温度'})
MERGE (o:Value {name: '577℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '液相线温度'})
MERGE (o:Value {name: '684℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '0.2%'})
MERGE (o:Alloy {name: 'Al-5Ti-C-3Ce'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Test {name: '金相组织'})
MERGE (o:Entity {name: '图4(a)'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Entity {name: '过热'})
MERGE (o:Value {name: '900℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '0.2%'})
MERGE (o:Alloy {name: 'Al-5Ti-C-3Ce'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.4%'})
MERGE (o:Element {name: 'Cu-P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Test {name: '金相组织'})
MERGE (o:Entity {name: '图4(b)'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Entity {name: '过热'})
MERGE (o:Value {name: '900℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Test {name: '金相组织'})
MERGE (o:Parameter {name: '熔体温度'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Element {name: 'Cu-P'})
MERGE (o:Alloy {name: 'Al-20%Si'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Value {name: '0.2%'})
MERGE (o:Alloy {name: 'Al-5Ti-1C-3Ce'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.4%'})
MERGE (o:Element {name: 'Cu-14P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Alloy {name: 'Al-20%Si'})
MERGE (o:Test {name: '显微组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图5'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Parameter {name: '过热温度'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图5(a)、(c)、(e)和(g)'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图5(b)、(d)、(f)和5(h)'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Parameter {name: '过热温度'})
MERGE (o:Value {name: '900℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Parameter {name: '过热温度'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Parameter {name: '过热温度'})
MERGE (o:Value {name: '800℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '过热温度'})
MERGE (o:Value {name: '900℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '过热温度'})
MERGE (o:Value {name: '1000℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '900℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '0.2%'})
MERGE (o:Alloy {name: 'Al-5Ti-C-3Ce'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Alloy {name: 'Al-5Ti-C-3Ce'})
MERGE (o:Alloy {name: 'Al-20%Si'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Value {name: '0.4%'})
MERGE (o:Element {name: 'Cu-P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Element {name: 'Cu-P'})
MERGE (o:Alloy {name: 'Al-30%Si'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Entity {name: '过热'})
MERGE (o:Value {name: '900℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '0.2%'})
MERGE (o:Alloy {name: 'Al-5Ti-C-3Ce'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.4%'})
MERGE (o:Element {name: 'Cu-P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Element {name: 'P'})
MERGE (o:Alloy {name: 'A390铝合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Parameter {name: '液相线温度'})
MERGE (o:Value {name: '655℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '固相线温度'})
MERGE (o:Value {name: '507℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Entity {name: '830C'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '45min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Alloy {name: 'A390铝合金'})
MERGE (o:Test {name: '微观组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '微观组织'})
MERGE (o:Entity {name: '图1'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Value {name: '0.005%'})
MERGE (o:Element {name: 'P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.020%'})
MERGE (o:Element {name: 'P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.020%'})
MERGE (o:Element {name: 'P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Element {name: 'P'})
MERGE (o:Alloy {name: 'A390铝合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Parameter {name: '浇注温度'})
MERGE (o:Entity {name: '700'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '浇注温度'})
MERGE (o:Entity {name: '740'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '浇注温度'})
MERGE (o:Entity {name: '780°C'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图3'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Alloy {name: 'A390铝合金'})
MERGE (o:Test {name: '显微组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Parameter {name: '浇注温度'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Value {name: '0.020%'})
MERGE (o:Element {name: 'P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Parameter {name: '浇注温度'})
MERGE (o:Value {name: '780℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Alloy {name: 'A390铝合金'})
MERGE (o:Test {name: '显微组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图4'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图5'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Element {name: 'P'})
MERGE (o:Alloy {name: 'A390铝合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Entity {name: '冷却速率'})
MERGE (o:Value {name: '7℃/s'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '冷却速率'})
MERGE (o:Value {name: '20℃/s'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '浇注温度'})
MERGE (o:Value {name: '780℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '0.015%'})
MERGE (o:Element {name: 'P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.020%'})
MERGE (o:Element {name: 'P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Entity {name: '冷却速率'})
MERGE (o:Value {name: '20C/s'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '浇注温度'})
MERGE (o:Entity {name: '780°C'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Element {name: 'P'})
MERGE (o:Alloy {name: 'Al-20Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '68.5'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '80.8'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: 'Al-20Si合金'})
MERGE (o:Entity {name: '硬度(HB)'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Value {name: '99.99%'})
MERGE (o:Element {name: 'Si'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Entity {name: 'La'})
MERGE (o:Alloy {name: 'AH10RE中间合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Entity {name: 'Ce'})
MERGE (o:Alloy {name: 'AH10RE中间合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '800℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '预热'})
MERGE (o:Value {name: '500℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '预热'})
MERGE (o:Value {name: '200℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '0.06%'})
MERGE (o:Element {name: 'P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Parameter {name: '浇注温度'})
MERGE (o:Value {name: '750℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Element {name: 'P'})
MERGE (o:Alloy {name: 'Al-20Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Value {name: '0.06%'})
MERGE (o:Element {name: 'P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.3%'})
MERGE (o:Entity {name: 'RE'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Entity {name: 'RE'})
MERGE (o:Alloy {name: 'Al-20Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Element {name: 'P'})
MERGE (o:Alloy {name: 'Al-20Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Value {name: '0.5%'})
MERGE (o:Entity {name: 'HF'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Entity {name: '载荷'})
MERGE (o:Value {name: '1kN'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Alloy {name: 'Al-20Si合金'})
MERGE (o:Test {name: '金相组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '金相组织'})
MERGE (o:Entity {name: '图1'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Test {name: '力学性能'})
MERGE (o:Entity {name: '图1'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Value {name: '0.06%'})
MERGE (o:Element {name: 'P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Element {name: 'P'})
MERGE (o:Alloy {name: 'Al-20Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Test {name: '金相组织'})
MERGE (o:Entity {name: '图2'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Alloy {name: 'Al-20Si合金'})
MERGE (o:Test {name: '金相组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-20Si合金'})
MERGE (o:Entity {name: '硬度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '图3'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Element {name: 'P'})
MERGE (o:Alloy {name: 'Al-20Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Parameter {name: '变质时间'})
MERGE (o:Value {name: '20min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '72.8'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Parameter {name: '变质时间'})
MERGE (o:Entity {name: '40'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '变质时间'})
MERGE (o:Value {name: '60min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '75.1'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '76.7'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Parameter {name: '变质时间'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Parameter {name: '变质时间'})
MERGE (o:Value {name: '80min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '79.6'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '图2d'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '74.9'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: 'Al-20Si合金'})
MERGE (o:Entity {name: '硬度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-20Si合金'})
MERGE (o:Entity {name: '硬度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '金相组织'})
MERGE (o:Entity {name: '图4'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Alloy {name: 'Al-20Si合金'})
MERGE (o:Test {name: '金相组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-20Si合金'})
MERGE (o:Entity {name: '硬度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '图5'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Test {name: '金相组织'})
MERGE (o:Parameter {name: '变质时间'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '75.5'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: 'Al-20Si合金'})
MERGE (o:Entity {name: '硬度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '图4a'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Parameter {name: '变质时间'})
MERGE (o:Value {name: '40min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '77.3'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Parameter {name: '变质时间'})
MERGE (o:Value {name: '60min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '80.8'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Parameter {name: '变质时间'})
MERGE (o:Value {name: '80min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '76.1'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: 'Al-20Si合金'})
MERGE (o:Entity {name: '硬度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '图4d'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Parameter {name: '变质时间'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Element {name: 'P'})
MERGE (o:Alloy {name: 'Al-20Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Entity {name: 'RE'})
MERGE (o:Alloy {name: 'Al-20Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Entity {name: 'X射线衍射图谱'})
MERGE (o:Parameter {name: '变质时间'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Alloy {name: 'Al-20Si合金'})
MERGE (o:Entity {name: 'X射线衍射图谱'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Parameter {name: '变质时间'})
MERGE (o:Value {name: '20min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '变质时间'})
MERGE (o:Value {name: '60min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Alloy {name: 'Al-20Si合金'})
MERGE (o:Entity {name: 'X射线衍射图谱'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: 'X射线衍射图谱'})
MERGE (o:Parameter {name: '变质时间'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Parameter {name: '变质时间'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Alloy {name: 'Al-20Si合金'})
MERGE (o:Entity {name: 'X射线衍射图谱'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: 'X射线衍射图谱'})
MERGE (o:Parameter {name: '变质时间'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Parameter {name: '变质时间'})
MERGE (o:Value {name: '60min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Element {name: 'P'})
MERGE (o:Alloy {name: 'Al-20Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Element {name: 'P'})
MERGE (o:Alloy {name: 'Al-20Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Value {name: '0.06%'})
MERGE (o:Element {name: 'P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '68.5'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '79.6'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: 'Al-20Si合金'})
MERGE (o:Entity {name: '硬度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Value {name: '0.06%'})
MERGE (o:Element {name: 'P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Element {name: 'P'})
MERGE (o:Alloy {name: 'Al-20Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Value {name: '0.3%'})
MERGE (o:Entity {name: 'RE'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '80.8'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: 'Al-20Si合金'})
MERGE (o:Entity {name: '硬度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-18Si合金'})
MERGE (o:Test {name: '显微组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-18Si合金'})
MERGE (o:Test {name: '力学性能'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-3P'})
MERGE (o:Alloy {name: 'Al-18Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Value {name: '0~1.0%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Alloy {name: 'Al-3P'})
MERGE (o:Alloy {name: 'Al-18Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Parameter {name: '变质温度'})
MERGE (o:Value {name: '750~850℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Parameter {name: '变质温度'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Test {name: '拉伸性能'})
MERGE (o:Parameter {name: '变质温度'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Alloy {name: 'Al-18Si合金'})
MERGE (o:Test {name: '拉伸性能'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-18Si合金'})
MERGE (o:Test {name: '显微组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Parameter {name: '变质温度'})
MERGE (o:Value {name: '800℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '0.6%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.8%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.8%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Parameter {name: '变质温度'})
MERGE (o:Value {name: '800℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Alloy {name: 'Al-3P'})
MERGE (o:Alloy {name: 'Al-18Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Value {name: '0.8%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Alloy {name: 'Al-18Si合金'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-18Si合金'})
MERGE (o:Entity {name: '伸长率'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Value {name: '99.7%'})
MERGE (o:Entity {name: 'A00铝锭'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Entity {name: 'A00铝锭'})
MERGE (o:Alloy {name: 'Al-18Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '800℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '0'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.2%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.4%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.6%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.8%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '1.0%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '850℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Entity {name: '800'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Entity {name: '750'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '0.8%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Parameter {name: '时间'})
MERGE (o:Value {name: '5min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '0.5%'})
MERGE (o:Entity {name: 'HF'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Alloy {name: 'Al-18Si合金'})
MERGE (o:Test {name: '显微组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-18Si合金'})
MERGE (o:Test {name: '拉伸性能'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '拉伸性能'})
MERGE (o:Entity {name: '图1'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Alloy {name: 'Al-18Si合金'})
MERGE (o:Test {name: '金相组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '金相组织'})
MERGE (o:Value {name: '800℃'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Alloy {name: 'Al-3P'})
MERGE (o:Alloy {name: 'Al-18Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Value {name: '0.2%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.6%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Alloy {name: 'Al-3P'})
MERGE (o:Alloy {name: 'Al-18Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Alloy {name: 'Al-3P'})
MERGE (o:Alloy {name: 'Al-18Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Value {name: '0.8%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Alloy {name: 'Al-3P'})
MERGE (o:Alloy {name: 'Al-18Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Alloy {name: 'Al-5Ti-B'})
MERGE (o:Alloy {name: 'Al-18Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Value {name: '0.8%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.2%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.4%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.6%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.8%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.6%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.8%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '1.0%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.8%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.6%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.8%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '1.0%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '1.0%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Alloy {name: 'Al-3P'})
MERGE (o:Alloy {name: 'Al-18Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Value {name: '0.8%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Test {name: '金相组织'})
MERGE (o:Entity {name: '图5'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Alloy {name: 'Al-18Si合金'})
MERGE (o:Test {name: '金相组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Parameter {name: '变质温度'})
MERGE (o:Value {name: '800℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '750℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '800℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '变质温度'})
MERGE (o:Value {name: '850℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '0.8%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Alloy {name: 'Al-3P'})
MERGE (o:Alloy {name: 'Al-18Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Value {name: '0.8%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Alloy {name: 'Al-18Si合金'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-18Si合金'})
MERGE (o:Entity {name: '伸长率'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-3P'})
MERGE (o:Alloy {name: 'Al-18Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Entity {name: '伸长率'})
MERGE (o:Entity {name: '表3'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Entity {name: '表3'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Entity {name: '伸长率'})
MERGE (o:Value {name: '3.2%'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '148MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: 'Al-18Si合金'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-18Si合金'})
MERGE (o:Entity {name: '伸长率'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '伸长率'})
MERGE (o:Entity {name: '表3'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Entity {name: '表3'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '174MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '伸长率'})
MERGE (o:Value {name: '6.7%'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Value {name: '0.8%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Alloy {name: 'Al-3P'})
MERGE (o:Alloy {name: 'Al-18Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Parameter {name: '变质温度'})
MERGE (o:Value {name: '800℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '0.6%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.8%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '0.8%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Parameter {name: '变质温度'})
MERGE (o:Value {name: '800℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Alloy {name: 'Al-18Si合金'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-18Si合金'})
MERGE (o:Entity {name: '伸长率'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Value {name: '0.8%'})
MERGE (o:Alloy {name: 'Al-3P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Test {name: '微观组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Test {name: '力学性能'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: 'Bi'})
MERGE (o:Alloy {name: 'Al-18%Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '136.76MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '伸长率'})
MERGE (o:Value {name: '0.82%'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Value {name: '3%'})
MERGE (o:Element {name: 'Bi'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '4%'})
MERGE (o:Element {name: 'Bi'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '5%'})
MERGE (o:Element {name: 'Bi'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Alloy {name: 'Al-18%Si-3%Bi合金'})
MERGE (o:Test {name: '力学性能'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-18%Si-3%Bi合金'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '168MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '189MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: 'Al-18%Si-3%Bi合金'})
MERGE (o:Entity {name: '摩擦试验'})
MERGE (s)-[:ALLOY_EXPERIMENT]->(o);
MERGE (s:Entity {name: '摩擦系数'})
MERGE (o:Entity {name: '0.4372'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '摩擦系数'})
MERGE (o:Entity {name: '0.3879'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: 'Al-18%Si-3%Bi合金'})
MERGE (o:Entity {name: '摩擦系数'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Parameter {name: '加热'})
MERGE (o:Value {name: '800℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '15min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '1%'})
MERGE (o:Element {name: '磷盐'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Entity {name: '降温'})
MERGE (o:Value {name: '750℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '10min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Value {name: '5min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '静置'})
MERGE (o:Value {name: '10min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Entity {name: '摩擦系数'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Entity {name: '磨损量'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: 'Bi'})
MERGE (o:Alloy {name: 'Al-18%Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Entity {name: '摩擦试验'})
MERGE (s)-[:ALLOY_EXPERIMENT]->(o);
MERGE (s:Parameter {name: '测试时间'})
MERGE (o:Value {name: '30min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '载荷'})
MERGE (o:Entity {name: '100N'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '转速'})
MERGE (o:Value {name: '100转/min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: 'X射线衍射图谱'})
MERGE (o:Entity {name: '图1'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Alloy {name: 'Al-18%Si-3%Bi合金'})
MERGE (o:Entity {name: 'X射线衍射图谱'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: 'Bi'})
MERGE (o:Alloy {name: 'Al-18%Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Value {name: '3%'})
MERGE (o:Element {name: 'Bi'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Element {name: 'Bi'})
MERGE (o:Alloy {name: 'Al-18%Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Test {name: '微观组织'})
MERGE (o:Entity {name: '图3'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Element {name: 'Bi'})
MERGE (o:Alloy {name: 'Al-18%Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Test {name: '微观组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: 'Bi'})
MERGE (o:Alloy {name: 'Al-18%Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Test {name: '铸态组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '铸态组织'})
MERGE (o:Entity {name: '图3a'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Test {name: '微观组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '微观组织'})
MERGE (o:Entity {name: '图3b'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Value {name: '1%'})
MERGE (o:Element {name: 'Bi'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Element {name: 'Bi'})
MERGE (o:Alloy {name: 'Al-18%Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Value {name: '2%'})
MERGE (o:Element {name: 'Bi'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '3%'})
MERGE (o:Element {name: 'Bi'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '4%'})
MERGE (o:Element {name: 'Bi'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '5%'})
MERGE (o:Element {name: 'Bi'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Test {name: '微观组织'})
MERGE (o:Entity {name: '图3e'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Test {name: '微观组织'})
MERGE (o:Entity {name: '图3f'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Value {name: '3%'})
MERGE (o:Element {name: 'Bi'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Test {name: '微观组织'})
MERGE (o:Entity {name: '图4'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Test {name: '微观组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: 'Bi'})
MERGE (o:Alloy {name: 'Al-18%Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Entity {name: '图6'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Test {name: '铸态组织'})
MERGE (o:Entity {name: '图6'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: 'Bi'})
MERGE (o:Alloy {name: 'Al-18%Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Entity {name: '图6'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '168MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Value {name: '3%'})
MERGE (o:Element {name: 'Bi'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '189MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: 'Bi'})
MERGE (o:Alloy {name: 'Al-18%Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Entity {name: '摩擦系数'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Entity {name: '磨损量'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Entity {name: '摩擦试验'})
MERGE (s)-[:ALLOY_EXPERIMENT]->(o);
MERGE (s:Entity {name: '摩擦系数'})
MERGE (o:Entity {name: '图7'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Entity {name: '磨损量'})
MERGE (o:Entity {name: '图7'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Element {name: 'Bi'})
MERGE (o:Alloy {name: 'Al-18%Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Entity {name: '摩擦系数'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Entity {name: '磨损量'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Value {name: '3%'})
MERGE (o:Element {name: 'Bi'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Entity {name: '摩擦系数'})
MERGE (o:Entity {name: '0.4372'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '摩擦系数'})
MERGE (o:Entity {name: '0.3879'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Entity {name: '摩擦系数'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: 'Bi'})
MERGE (o:Alloy {name: 'Al-18%Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Entity {name: '磨损量'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Value {name: '4%'})
MERGE (o:Element {name: 'Bi'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Value {name: '5%'})
MERGE (o:Element {name: 'Bi'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Entity {name: '摩擦系数'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-18%Si合金'})
MERGE (o:Entity {name: '磨损量'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: 'Bi'})
MERGE (o:Alloy {name: 'Al-18%Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Element {name: 'Bi'})
MERGE (o:Alloy {name: 'Al-18%Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Value {name: '3%'})
MERGE (o:Element {name: 'Bi'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '168MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '189MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Parameter {name: '温度'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '170MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '78MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: 'Al-27%Si合金'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '20℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '300℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Alloy {name: 'Al-42%Si合金'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '200℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '300℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '101MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Parameter {name: '温度'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Parameter {name: '温度'})
MERGE (s)-[:TEST_PARAMETER]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '57MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: 'Al-60%Si合金'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '摩擦因数'})
MERGE (o:Entity {name: '0.14141'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '摩擦因数'})
MERGE (o:Entity {name: '0.12956'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '135HBS'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '298MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '屈服强度'})
MERGE (o:Element {name: '251MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '761HV0.1'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '转速'})
MERGE (o:Value {name: '200r/min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '150℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '试验时间'})
MERGE (o:Entity {name: '4h'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '磨合时间'})
MERGE (o:Entity {name: '1h'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '磨合载荷'})
MERGE (o:Element {name: '5MPa'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '加载载荷'})
MERGE (o:Element {name: '20MPa'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '摩擦磨损试验'})
MERGE (o:Entity {name: '转速'})
MERGE (s)-[:EXPERIMENT_PARAMETER]->(o);
MERGE (s:Entity {name: '摩擦磨损试验'})
MERGE (o:Parameter {name: '温度'})
MERGE (s)-[:EXPERIMENT_PARAMETER]->(o);
MERGE (s:Entity {name: '摩擦磨损试验'})
MERGE (o:Parameter {name: '试验时间'})
MERGE (s)-[:EXPERIMENT_PARAMETER]->(o);
MERGE (s:Entity {name: '摩擦磨损试验'})
MERGE (o:Parameter {name: '磨合时间'})
MERGE (s)-[:EXPERIMENT_PARAMETER]->(o);
MERGE (s:Entity {name: '摩擦磨损试验'})
MERGE (o:Entity {name: '磨合载荷'})
MERGE (s)-[:EXPERIMENT_PARAMETER]->(o);
MERGE (s:Entity {name: '摩擦磨损试验'})
MERGE (o:Entity {name: '加载载荷'})
MERGE (s)-[:EXPERIMENT_PARAMETER]->(o);
MERGE (s:Entity {name: '摩擦因数'})
MERGE (o:Entity {name: '0.14141'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '摩擦因数'})
MERGE (o:Entity {name: '0.12956'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '摩擦因数'})
MERGE (o:Entity {name: '图4'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Entity {name: '摩擦因数'})
MERGE (o:Entity {name: '图4'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Entity {name: '摩擦因数'})
MERGE (o:Entity {name: '0.14141'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '摩擦因数'})
MERGE (o:Entity {name: '0.12956'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: 'Al-25Si-4Cu-Mg合金'})
MERGE (o:Test {name: '微观组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-25Si-4Cu-Mg合金'})
MERGE (o:Test {name: '力学性能'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-25Si-4Cu-Mg合金'})
MERGE (o:Test {name: '微观组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-25Si-4Cu-Mg合金'})
MERGE (o:Test {name: '力学性能'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '59.3HRB'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '88.6HRB'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '88.6HRB'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '92.5HRB'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '92.5HRB'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '445MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '92.5HRB'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '445MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: 'Al-25Si-4Cu-Mg'})
MERGE (o:Entity {name: '硬度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-25Si-4Cu-Mg'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-25Si-4Cu-Mg'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '450MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '热膨胀系数'})
MERGE (o:Entity {name: '14.76×10−6'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '热膨胀系数'})
MERGE (o:Entity {name: '9.75×10−6'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '热膨胀系数'})
MERGE (o:Entity {name: '9.29×10−6/K'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: '50%SiAl合金'})
MERGE (o:Entity {name: '热膨胀系数'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: '42%SiAl'})
MERGE (o:Entity {name: '热膨胀系数'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: '27%SiAl'})
MERGE (o:Entity {name: '热膨胀系数'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '196MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '抗弯强度'})
MERGE (o:Element {name: '278MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '伸长率'})
MERGE (o:Value {name: '9.5%'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: '27%SiAl合金'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: '27%SiAl合金'})
MERGE (o:Entity {name: '抗弯强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: '27%SiAl合金'})
MERGE (o:Entity {name: '伸长率'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '伸长率'})
MERGE (o:Value {name: '1%'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Element {name: '42%SiAl'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: '42%SiAl'})
MERGE (o:Entity {name: '抗弯强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: '42%SiAl'})
MERGE (o:Entity {name: '伸长率'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: '50%SiAl'})
MERGE (o:Entity {name: '伸长率'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: '50%SiAl'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: '50%SiAl'})
MERGE (o:Entity {name: '抗弯强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '140MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '抗弯强度'})
MERGE (o:Element {name: '220MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Parameter {name: '温度'})
MERGE (o:Value {name: '540℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '压力'})
MERGE (o:Element {name: '110MPa'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温'})
MERGE (o:Entity {name: '4h'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Element {name: '50%SiAl'})
MERGE (o:Test {name: '金相组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '金相组织'})
MERGE (o:Entity {name: '图1'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Entity {name: '冷却速率'})
MERGE (o:Value {name: '10K/s'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '冷却速率'})
MERGE (o:Value {name: '102~103K/s'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '冷却速率'})
MERGE (o:Value {name: '10~103K/s'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '196MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Element {name: '27%SiAl'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '伸长率'})
MERGE (o:Value {name: '9.5%'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '抗弯强度'})
MERGE (o:Element {name: '278MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Element {name: '27%SiAl'})
MERGE (o:Entity {name: '伸长率'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: '27%SiAl'})
MERGE (o:Entity {name: '抗弯强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '伸长率'})
MERGE (o:Value {name: '1%'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '140MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '抗弯强度'})
MERGE (o:Element {name: '220MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Element {name: '42%SiAl'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: '42%SiAl'})
MERGE (o:Entity {name: '抗弯强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: '42%SiAl'})
MERGE (o:Entity {name: '伸长率'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: '50%SiAl'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: '50%SiAl'})
MERGE (o:Entity {name: '抗弯强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: '50%SiAl'})
MERGE (o:Entity {name: '伸长率'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '伸长率'})
MERGE (o:Value {name: '9.5%'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: '27%SiAl合金'})
MERGE (o:Entity {name: '伸长率'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '热膨胀系数'})
MERGE (o:Entity {name: '14.76×10−6'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '热膨胀系数'})
MERGE (o:Entity {name: '9.75×10−6'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '热膨胀系数'})
MERGE (o:Entity {name: '9.29×10−6/K'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Element {name: '27%SiAl'})
MERGE (o:Entity {name: '热膨胀系数'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: '42%SiAl'})
MERGE (o:Entity {name: '热膨胀系数'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: '50%SiAl合金'})
MERGE (o:Entity {name: '热膨胀系数'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '伸长率'})
MERGE (o:Value {name: '9.5%'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '196MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '抗弯强度'})
MERGE (o:Element {name: '278MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Element {name: '27%SiAl'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: '27%SiAl'})
MERGE (o:Entity {name: '抗弯强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Element {name: '27%SiAl'})
MERGE (o:Entity {name: '伸长率'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '99HBW'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '硬度'})
MERGE (o:Entity {name: '116.5HBW'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: 'Al-20Si合金'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '195.6MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: 'Al-20Si合金'})
MERGE (o:Test {name: '微观组织'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Test {name: '微观组织'})
MERGE (o:Entity {name: '图3'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Test {name: '微观组织'})
MERGE (o:Entity {name: '图4'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '195.6MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '195.6MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '125.25MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '伸长率'})
MERGE (o:Value {name: '0.48%'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '136.76MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '伸长率'})
MERGE (o:Value {name: '0.82%'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Element {name: '102.7MPa'})
MERGE (s)-[:TEST_N_TEST_V]->(o);
MERGE (s:Alloy {name: 'Al-30Si合金'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-30Si合金'})
MERGE (o:Entity {name: '伸长率'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Entity {name: '图4'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Entity {name: '伸长率'})
MERGE (o:Entity {name: '图4'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Entity {name: '升温'})
MERGE (o:Value {name: '800℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Entity {name: '升温'})
MERGE (o:Value {name: '900℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Alloy {name: 'Al-30%Si合金'})
MERGE (o:Entity {name: '摩擦磨损'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-30%Si合金'})
MERGE (o:Entity {name: '摩擦系数'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Value {name: '0.08%'})
MERGE (o:Element {name: 'P'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Parameter {name: '保温时间'})
MERGE (o:Value {name: '15min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温时间'})
MERGE (o:Value {name: '45min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温时间'})
MERGE (o:Value {name: '75min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '保温时间'})
MERGE (o:Value {name: '105min'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '熔体温度'})
MERGE (o:Value {name: '820~830℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Alloy {name: 'Al-30Si合金'})
MERGE (o:Entity {name: '抗拉强度'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Alloy {name: 'Al-30Si合金'})
MERGE (o:Entity {name: '伸长率'})
MERGE (s)-[:HAS_TEST]->(o);
MERGE (s:Entity {name: '抗拉强度'})
MERGE (o:Entity {name: '图4'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Entity {name: '伸长率'})
MERGE (o:Entity {name: '图4'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Entity {name: 'Y'})
MERGE (o:Alloy {name: 'Al-20Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Element {name: 'Pr'})
MERGE (o:Alloy {name: 'Al-20Si合金'})
MERGE (s)-[:CONTAINS_ELEMENT]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图1(a)'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图1c'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
MERGE (s:Entity {name: '调温'})
MERGE (o:Value {name: '780℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '变质温度'})
MERGE (o:Value {name: '760℃'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Parameter {name: '变质时间'})
MERGE (o:Entity {name: '0.5h'})
MERGE (s)-[:HAS_PARAMETER_VALUE]->(o);
MERGE (s:Value {name: '0.5%'})
MERGE (o:Entity {name: 'HF'})
MERGE (s)-[:HAS_CONCENTRATION]->(o);
MERGE (s:Test {name: '显微组织'})
MERGE (o:Entity {name: '图2'})
MERGE (s)-[:TEST_RESULT_IMAGE]->(o);
