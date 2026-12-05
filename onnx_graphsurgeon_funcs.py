"""مولّد تلقائياً — مكتبة onnx_graphsurgeon لـ APL.

مكتبة onnx_graphsurgeon للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية onnx_graphsurgeon، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ONNX_GRAPHSURGEON_FUNCS = {
    "ونكس_جرافسورجيون_جراف_باتيرن_جراف_باتيرن_باتيرن_مابينج": "onnx_graphsurgeon.graph_pattern.graph_pattern.PatternMapping",
    "ونكس_جرافسورجيون_جراف_باتيرن_جراف_باتيرن_باتيرن_مابينج_جلب": "onnx_graphsurgeon.graph_pattern.graph_pattern.PatternMapping.get",
    "ونكس_جرافسورجيون_جراف_باتيرن_جراف_باتيرن_باتيرن_مابينج_ضبط_اوتبوت_ونكس_تينسور": "onnx_graphsurgeon.graph_pattern.graph_pattern.PatternMapping.set_output_onnx_tensor",
    "ونكس_جرافسورجيون_جراف_باتيرن_جراف_باتيرن_باتيرن_مابينج_ضبط_كونستانت_ونكس_تينسور": "onnx_graphsurgeon.graph_pattern.graph_pattern.PatternMapping.set_constant_onnx_tensor",
    "ونكس_جرافسورجيون_جراف_باتيرن_جراف_باتيرن_باتيرن_مابينج_ضبط_ينبوت_ونكس_تينسور": "onnx_graphsurgeon.graph_pattern.graph_pattern.PatternMapping.set_input_onnx_tensor",
    "ونكس_جرافسورجيون_جراف_باتيرن_جراف_باتيرن_جراف_باتيرن": "onnx_graphsurgeon.graph_pattern.graph_pattern.GraphPattern",
    "ونكس_جرافسورجيون_جراف_باتيرن_جراف_باتيرن_جراف_باتيرن_أضف": "onnx_graphsurgeon.graph_pattern.graph_pattern.GraphPattern.add",
    "ونكس_جرافسورجيون_جراف_باتيرن_جراف_باتيرن_جراف_باتيرن_جلب_ينباوند_ور_اوتباوند_ونكس_نود": "onnx_graphsurgeon.graph_pattern.graph_pattern.GraphPattern.get_inbound_or_outbound_onnx_node",
    "ونكس_جرافسورجيون_جراف_باتيرن_جراف_باتيرن_جراف_باتيرن_ضبط_اوتبوت_تينسورس": "onnx_graphsurgeon.graph_pattern.graph_pattern.GraphPattern.set_output_tensors",
    "ونكس_جرافسورجيون_جراف_باتيرن_جراف_باتيرن_جراف_باتيرن_طابق": "onnx_graphsurgeon.graph_pattern.graph_pattern.GraphPattern.match",
    "ونكس_جرافسورجيون_جراف_باتيرن_جراف_باتيرن_جراف_باتيرن_طابق_كل": "onnx_graphsurgeon.graph_pattern.graph_pattern.GraphPattern.match_all",
    "ونكس_جرافسورجيون_جراف_باتيرن_جراف_باتيرن_جراف_باتيرن_فاريابل": "onnx_graphsurgeon.graph_pattern.graph_pattern.GraphPattern.variable",
    "ونكس_جرافسورجيون_جراف_باتيرن_جراف_باتيرن_جراف_باتيرن_كونستانت": "onnx_graphsurgeon.graph_pattern.graph_pattern.GraphPattern.constant",
    "ونكس_جرافسورجيون_لوجير_لوجير_سجل_نمط": "onnx_graphsurgeon.logger.logger.LogMode",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير": "onnx_graphsurgeon.logger.logger.Logger",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير_خطأ": "onnx_graphsurgeon.logger.logger.Logger.error",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير_ديبوج": "onnx_graphsurgeon.logger.logger.Logger.debug",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير_ريجيستير_رد_نداء": "onnx_graphsurgeon.logger.logger.Logger.register_callback",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير_سجل": "onnx_graphsurgeon.logger.logger.Logger.log",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير_سوبريس": "onnx_graphsurgeon.logger.logger.Logger.suppress",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير_سوبريس_2": "onnx_graphsurgeon.logger.logger.LoggerSuppress",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير_فيربوس": "onnx_graphsurgeon.logger.logger.Logger.verbose",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير_كريتيكال": "onnx_graphsurgeon.logger.logger.Logger.critical",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير_معلومات": "onnx_graphsurgeon.logger.logger.Logger.info",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير_وارنينج": "onnx_graphsurgeon.logger.logger.Logger.warning",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير_ولترا_فيربوس": "onnx_graphsurgeon.logger.logger.Logger.ultra_verbose",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير_يندينت": "onnx_graphsurgeon.logger.logger.Logger.indent",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير_يندينت_2": "onnx_graphsurgeon.logger.logger.LoggerIndent",
    "ونكس_جرافسورجيون_وتيل_استثناء_ونكس_جراف_سورجيون_استثناء": "onnx_graphsurgeon.util.exception.OnnxGraphSurgeonException",
    "ونكس_جرافسورجيون_وتيل_ميسك_افتراضي_قيمة": "onnx_graphsurgeon.util.misc.default_value",
    "ونكس_جرافسورجيون_وتيل_ميسك_سينتشرونيزيد_قائمة": "onnx_graphsurgeon.util.misc.SynchronizedList",
    "ونكس_جرافسورجيون_وتيل_ميسك_سينتشرونيزيد_قائمة_أدرج": "onnx_graphsurgeon.util.misc.SynchronizedList.insert",
    "ونكس_جرافسورجيون_وتيل_ميسك_سينتشرونيزيد_قائمة_ألحق": "onnx_graphsurgeon.util.misc.SynchronizedList.append",
    "ونكس_جرافسورجيون_وتيل_ميسك_سينتشرونيزيد_قائمة_احذف": "onnx_graphsurgeon.util.misc.SynchronizedList.remove",
    "ونكس_جرافسورجيون_وتيل_ميسك_سينتشرونيزيد_قائمة_اسحب": "onnx_graphsurgeon.util.misc.SynchronizedList.pop",
    "ونكس_جرافسورجيون_وتيل_ميسك_سينتشرونيزيد_قائمة_امسح": "onnx_graphsurgeon.util.misc.SynchronizedList.clear",
    "ونكس_جرافسورجيون_وتيل_ميسك_سينتشرونيزيد_قائمة_مدّد": "onnx_graphsurgeon.util.misc.SynchronizedList.extend",
    "ونكس_جرافسورجيون_وتيل_ميسك_فولوم": "onnx_graphsurgeon.util.misc.volume",
    "ونكس_جرافسورجيون_وتيل_ميسك_كومبين_ديكتس": "onnx_graphsurgeon.util.misc.combine_dicts",
    "ونكس_جرافسورجيون_وتيل_ميسك_كونفيرت_إلى_ونكس_اتر_نوع": "onnx_graphsurgeon.util.misc.convert_to_onnx_attr_type",
    "ونكس_جرافسورجيون_وتيل_ميسك_كونفيرت_فروم_ونكس_اتر_نوع": "onnx_graphsurgeon.util.misc.convert_from_onnx_attr_type",
    "ونكس_جرافسورجيون_وتيل_ميسك_هل_ديناميك_ديمينسيون": "onnx_graphsurgeon.util.misc.is_dynamic_dimension",
    "ونكس_جرافسورجيون_وتيل_ميسك_هل_ديناميك_شاب": "onnx_graphsurgeon.util.misc.is_dynamic_shape",
    "ونكس_جرافسورجيون_ير_تينسور_تينسور": "onnx_graphsurgeon.ir.tensor.Tensor",
    "ونكس_جرافسورجيون_ير_تينسور_تينسور_إلى_فاريابل": "onnx_graphsurgeon.ir.tensor.Tensor.to_variable",
    "ونكس_جرافسورجيون_ير_تينسور_تينسور_إلى_كونستانت": "onnx_graphsurgeon.ir.tensor.Tensor.to_constant",
    "ونكس_جرافسورجيون_ير_تينسور_تينسور_هل_يمبتي": "onnx_graphsurgeon.ir.tensor.Tensor.is_empty",
    "ونكس_جرافسورجيون_ير_تينسور_تينسور_و": "onnx_graphsurgeon.ir.tensor.Tensor.o",
    "ونكس_جرافسورجيون_ير_تينسور_تينسور_ي": "onnx_graphsurgeon.ir.tensor.Tensor.i",
    "ونكس_جرافسورجيون_ير_تينسور_سبارس_قيم": "onnx_graphsurgeon.ir.tensor.SparseValues",
    "ونكس_جرافسورجيون_ير_تينسور_سبارس_قيم_حمّل": "onnx_graphsurgeon.ir.tensor.SparseValues.load",
    "ونكس_جرافسورجيون_ير_تينسور_فاريابل": "onnx_graphsurgeon.ir.tensor.Variable",
    "ونكس_جرافسورجيون_ير_تينسور_فاريابل_إلى_كونستانت": "onnx_graphsurgeon.ir.tensor.Variable.to_constant",
    "ونكس_جرافسورجيون_ير_تينسور_فاريابل_انسخ": "onnx_graphsurgeon.ir.tensor.Variable.copy",
    "ونكس_جرافسورجيون_ير_تينسور_فاريابل_يمبتي": "onnx_graphsurgeon.ir.tensor.Variable.empty",
    "ونكس_جرافسورجيون_ير_تينسور_كسول_قيم": "onnx_graphsurgeon.ir.tensor.LazyValues",
    "ونكس_جرافسورجيون_ير_تينسور_كسول_قيم_حمّل": "onnx_graphsurgeon.ir.tensor.LazyValues.load",
    "ونكس_جرافسورجيون_ير_تينسور_كونستانت": "onnx_graphsurgeon.ir.tensor.Constant",
    "ونكس_جرافسورجيون_ير_تينسور_كونستانت_إلى_فاريابل": "onnx_graphsurgeon.ir.tensor.Constant.to_variable",
    "ونكس_جرافسورجيون_ير_تينسور_كونستانت_انسخ": "onnx_graphsurgeon.ir.tensor.Constant.copy",
    "ونكس_جرافسورجيون_ير_جراف_جراف": "onnx_graphsurgeon.ir.graph.Graph",
    "ونكس_جرافسورجيون_ير_جراف_جراف_انسخ": "onnx_graphsurgeon.ir.graph.Graph.copy",
    "ونكس_جرافسورجيون_ير_جراف_جراف_توبوسورت": "onnx_graphsurgeon.ir.graph.Graph.toposort",
    "ونكس_جرافسورجيون_ير_جراف_جراف_تينسورس": "onnx_graphsurgeon.ir.graph.Graph.tensors",
    "ونكس_جرافسورجيون_ير_جراف_جراف_ريجيستير": "onnx_graphsurgeon.ir.graph.Graph.register",
    "ونكس_جرافسورجيون_ير_جراف_جراف_سوبجرافس": "onnx_graphsurgeon.ir.graph.Graph.subgraphs",
    "ونكس_جرافسورجيون_ير_جراف_جراف_فولد_كونستانتس": "onnx_graphsurgeon.ir.graph.Graph.fold_constants",
    "ونكس_جرافسورجيون_ير_جراف_جراف_كلينوب": "onnx_graphsurgeon.ir.graph.Graph.cleanup",
    "ونكس_جرافسورجيون_ير_جراف_جراف_لير": "onnx_graphsurgeon.ir.graph.Graph.layer",
    "ونكس_جرافسورجيون_ير_جراف_جراف_نود_يدس": "onnx_graphsurgeon.ir.graph.Graph.node_ids",
    "ونكس_جرافسورجيون_ير_جراف_نود_ID_ادير": "onnx_graphsurgeon.ir.graph.NodeIDAdder",
    "ونكس_جرافسورجيون_ير_فونكتيون_فونكتيون": "onnx_graphsurgeon.ir.function.Function",
    "ونكس_جرافسورجيون_ير_فونكتيون_فونكتيون_انسخ": "onnx_graphsurgeon.ir.function.Function.copy",
    "ونكس_جرافسورجيون_ير_فونكتيون_فونكتيون_توبوسورت": "onnx_graphsurgeon.ir.function.Function.toposort",
    "ونكس_جرافسورجيون_ير_فونكتيون_فونكتيون_فولد_كونستانتس": "onnx_graphsurgeon.ir.function.Function.fold_constants",
    "ونكس_جرافسورجيون_ير_فونكتيون_فونكتيون_كلينوب": "onnx_graphsurgeon.ir.function.Function.cleanup",
    "ونكس_جرافسورجيون_ير_نود_نود": "onnx_graphsurgeon.ir.node.Node",
    "ونكس_جرافسورجيون_ير_نود_نود_انسخ": "onnx_graphsurgeon.ir.node.Node.copy",
    "ونكس_جرافسورجيون_ير_نود_نود_سوبجرافس": "onnx_graphsurgeon.ir.node.Node.subgraphs",
    "ونكس_جرافسورجيون_ير_نود_نود_و": "onnx_graphsurgeon.ir.node.Node.o",
    "ونكس_جرافسورجيون_ير_نود_نود_ي": "onnx_graphsurgeon.ir.node.Node.i",
    "ونكس_جرافسورجيون_يكسبورتيرس_أساس_يكسبورتير_أساس_يكسبورتير": "onnx_graphsurgeon.exporters.base_exporter.BaseExporter",
    "ونكس_جرافسورجيون_يكسبورتيرس_أساس_يكسبورتير_أساس_يكسبورتير_يكسبورت_جراف": "onnx_graphsurgeon.exporters.base_exporter.BaseExporter.export_graph",
    "ونكس_جرافسورجيون_يكسبورتيرس_ونكس_يكسبورتير_تشيك_دوبليكات_نود_ناميس": "onnx_graphsurgeon.exporters.onnx_exporter.check_duplicate_node_names",
    "ونكس_جرافسورجيون_يكسبورتيرس_ونكس_يكسبورتير_حدّث_يمبورت_دومينس": "onnx_graphsurgeon.exporters.onnx_exporter.update_import_domains",
    "ونكس_جرافسورجيون_يكسبورتيرس_ونكس_يكسبورتير_دتيب_إلى_ونكس": "onnx_graphsurgeon.exporters.onnx_exporter.dtype_to_onnx",
    "ونكس_جرافسورجيون_يكسبورتيرس_ونكس_يكسبورتير_كونستانت_إلى_ونكس_تينسور": "onnx_graphsurgeon.exporters.onnx_exporter.constant_to_onnx_tensor",
    "ونكس_جرافسورجيون_يكسبورتيرس_ونكس_يكسبورتير_نومبي_اري_كونفيرتير": "onnx_graphsurgeon.exporters.onnx_exporter.NumpyArrayConverter",
    "ونكس_جرافسورجيون_يكسبورتيرس_ونكس_يكسبورتير_ونكس_يكسبورتير": "onnx_graphsurgeon.exporters.onnx_exporter.OnnxExporter",
    "ونكس_جرافسورجيون_يكسبورتيرس_ونكس_يكسبورتير_ونكس_يكسبورتير_يكسبورت_اتريبوتيس": "onnx_graphsurgeon.exporters.onnx_exporter.OnnxExporter.export_attributes",
    "ونكس_جرافسورجيون_يكسبورتيرس_ونكس_يكسبورتير_ونكس_يكسبورتير_يكسبورت_تينسور_بروتو": "onnx_graphsurgeon.exporters.onnx_exporter.OnnxExporter.export_tensor_proto",
    "ونكس_جرافسورجيون_يكسبورتيرس_ونكس_يكسبورتير_ونكس_يكسبورتير_يكسبورت_جراف": "onnx_graphsurgeon.exporters.onnx_exporter.OnnxExporter.export_graph",
    "ونكس_جرافسورجيون_يكسبورتيرس_ونكس_يكسبورتير_ونكس_يكسبورتير_يكسبورت_سبارس_تينسور_بروتو": "onnx_graphsurgeon.exporters.onnx_exporter.OnnxExporter.export_sparse_tensor_proto",
    "ونكس_جرافسورجيون_يكسبورتيرس_ونكس_يكسبورتير_ونكس_يكسبورتير_يكسبورت_فونكتيون": "onnx_graphsurgeon.exporters.onnx_exporter.OnnxExporter.export_function",
    "ونكس_جرافسورجيون_يكسبورتيرس_ونكس_يكسبورتير_ونكس_يكسبورتير_يكسبورت_قيمة_معلومات_بروتو": "onnx_graphsurgeon.exporters.onnx_exporter.OnnxExporter.export_value_info_proto",
    "ونكس_جرافسورجيون_يكسبورتيرس_ونكس_يكسبورتير_ونكس_يكسبورتير_يكسبورت_نود": "onnx_graphsurgeon.exporters.onnx_exporter.OnnxExporter.export_node",
    "ونكس_جرافسورجيون_يكسبورتيرس_ونكس_يكسبورتير_يكسبورت_ونكس": "onnx_graphsurgeon.exporters.onnx_exporter.export_onnx",
    "ونكس_جرافسورجيون_يمبورتيرس_أساس_يمبورتير_أساس_يمبورتير": "onnx_graphsurgeon.importers.base_importer.BaseImporter",
    "ونكس_جرافسورجيون_يمبورتيرس_أساس_يمبورتير_أساس_يمبورتير_يمبورت_جراف": "onnx_graphsurgeon.importers.base_importer.BaseImporter.import_graph",
    "ونكس_جرافسورجيون_يمبورتيرس_ونكس_يمبورتير_جلب_دتيب_اسم": "onnx_graphsurgeon.importers.onnx_importer.get_dtype_name",
    "ونكس_جرافسورجيون_يمبورتيرس_ونكس_يمبورتير_جلب_نومبي_نوع": "onnx_graphsurgeon.importers.onnx_importer.get_numpy_type",
    "ونكس_جرافسورجيون_يمبورتيرس_ونكس_يمبورتير_جلب_ونكس_تينسور_دتيب": "onnx_graphsurgeon.importers.onnx_importer.get_onnx_tensor_dtype",
    "ونكس_جرافسورجيون_يمبورتيرس_ونكس_يمبورتير_جلب_ونكس_تينسور_شاب": "onnx_graphsurgeon.importers.onnx_importer.get_onnx_tensor_shape",
    "ونكس_جرافسورجيون_يمبورتيرس_ونكس_يمبورتير_جلب_ونكس_تينسور_نوع": "onnx_graphsurgeon.importers.onnx_importer.get_onnx_tensor_type",
    "ونكس_جرافسورجيون_يمبورتيرس_ونكس_يمبورتير_جلب_يتيمسيز": "onnx_graphsurgeon.importers.onnx_importer.get_itemsize",
    "ونكس_جرافسورجيون_يمبورتيرس_ونكس_يمبورتير_ونكس_يمبورتير": "onnx_graphsurgeon.importers.onnx_importer.OnnxImporter",
    "ونكس_جرافسورجيون_يمبورتيرس_ونكس_يمبورتير_ونكس_يمبورتير_جلب_وبسيت": "onnx_graphsurgeon.importers.onnx_importer.OnnxImporter.get_opset",
    "ونكس_جرافسورجيون_يمبورتيرس_ونكس_يمبورتير_ونكس_يمبورتير_جلب_يمبورت_دومينس": "onnx_graphsurgeon.importers.onnx_importer.OnnxImporter.get_import_domains",
    "ونكس_جرافسورجيون_يمبورتيرس_ونكس_يمبورتير_ونكس_يمبورتير_يمبورت_اتريبوتيس": "onnx_graphsurgeon.importers.onnx_importer.OnnxImporter.import_attributes",
    "ونكس_جرافسورجيون_يمبورتيرس_ونكس_يمبورتير_ونكس_يمبورتير_يمبورت_تينسور": "onnx_graphsurgeon.importers.onnx_importer.OnnxImporter.import_tensor",
    "ونكس_جرافسورجيون_يمبورتيرس_ونكس_يمبورتير_ونكس_يمبورتير_يمبورت_جراف": "onnx_graphsurgeon.importers.onnx_importer.OnnxImporter.import_graph",
    "ونكس_جرافسورجيون_يمبورتيرس_ونكس_يمبورتير_ونكس_يمبورتير_يمبورت_فونكتيون": "onnx_graphsurgeon.importers.onnx_importer.OnnxImporter.import_function",
    "ونكس_جرافسورجيون_يمبورتيرس_ونكس_يمبورتير_ونكس_يمبورتير_يمبورت_نود": "onnx_graphsurgeon.importers.onnx_importer.OnnxImporter.import_node",
    "ونكس_جرافسورجيون_يمبورتيرس_ونكس_يمبورتير_يمبورت_ونكس": "onnx_graphsurgeon.importers.onnx_importer.import_onnx",
}

ONNX_GRAPHSURGEON_CONSTS = {
    "ونكس_جرافسورجيون_لوجير_لوجير_سجل_نمط_EACH": "onnx_graphsurgeon.logger.logger.LogMode.EACH",
    "ونكس_جرافسورجيون_لوجير_لوجير_سجل_نمط_ONCE": "onnx_graphsurgeon.logger.logger.LogMode.ONCE",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير_DEBUG": "onnx_graphsurgeon.logger.logger.Logger.DEBUG",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير_ERROR": "onnx_graphsurgeon.logger.logger.Logger.ERROR",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير_INFO": "onnx_graphsurgeon.logger.logger.Logger.INFO",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير_ULTRA_فيربوس": "onnx_graphsurgeon.logger.logger.Logger.ULTRA_VERBOSE",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير_فيربوس_2": "onnx_graphsurgeon.logger.logger.Logger.VERBOSE",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير_كريتيكال_2": "onnx_graphsurgeon.logger.logger.Logger.CRITICAL",
    "ونكس_جرافسورجيون_لوجير_لوجير_لوجير_وارنينج_2": "onnx_graphsurgeon.logger.logger.Logger.WARNING",
    "ونكس_جرافسورجيون_ير_تينسور_تينسور_ديناميك": "onnx_graphsurgeon.ir.tensor.Tensor.DYNAMIC",
    "ونكس_جرافسورجيون_ير_جراف_جراف_افتراضي_OPSET": "onnx_graphsurgeon.ir.graph.Graph.DEFAULT_OPSET",
    "ونكس_جرافسورجيون_ير_فونكتيون_فونكتيون_افتراضي_دومين": "onnx_graphsurgeon.ir.function.Function.DEFAULT_DOMAIN",
}

IMPORT_MODULES = ['onnx_graphsurgeon', 'onnx_graphsurgeon.exporters.base_exporter', 'onnx_graphsurgeon.exporters.onnx_exporter', 'onnx_graphsurgeon.graph_pattern.graph_pattern', 'onnx_graphsurgeon.importers.base_importer', 'onnx_graphsurgeon.importers.onnx_importer', 'onnx_graphsurgeon.ir.function', 'onnx_graphsurgeon.ir.graph', 'onnx_graphsurgeon.ir.node', 'onnx_graphsurgeon.ir.tensor', 'onnx_graphsurgeon.logger.logger', 'onnx_graphsurgeon.util.exception', 'onnx_graphsurgeon.util.misc']
IMPORT_CHECK = r"(?<![\w.])(?:onnx_graphsurgeon)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ONNX_GRAPHSURGEON_HELP = [
    "# onnx_graphsurgeon - مكتبة onnx_graphsurgeon للغة APL",
]

_ONNX_GRAPHSURGEON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _onnx_graphsurgeon_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ONNX_GRAPHSURGEON_CONSTS:
        return ONNX_GRAPHSURGEON_CONSTS[word]
    if word in ONNX_GRAPHSURGEON_FUNCS:
        return ONNX_GRAPHSURGEON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ONNX_GRAPHSURGEON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ONNX_GRAPHSURGEON_TOKEN.sub(_onnx_graphsurgeon_replace, text)
