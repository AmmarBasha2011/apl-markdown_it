"""مولّد تلقائياً — مكتبة markdown_it لـ APL.

محلل ماركداون.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية markdown_it، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MARKDOWN_IT_FUNCS = {
    "ماركداون_ات_بارسير_بلوك_بارسير_بلوك": "markdown_it.parser_block.ParserBlock",
    "ماركداون_ات_بارسير_بلوك_بارسير_بلوك_بارس": "markdown_it.parser_block.ParserBlock.parse",
    "ماركداون_ات_بارسير_بلوك_بارسير_بلوك_توكينيز": "markdown_it.parser_block.ParserBlock.tokenize",
    "ماركداون_ات_بارسير_كور_بارسير_كور": "markdown_it.parser_core.ParserCore",
    "ماركداون_ات_بارسير_كور_بارسير_كور_بروسيس": "markdown_it.parser_core.ParserCore.process",
    "ماركداون_ات_بارسير_ينلين_بارسير_ينلين": "markdown_it.parser_inline.ParserInline",
    "ماركداون_ات_بارسير_ينلين_بارسير_ينلين_أضف_تيرميناتور_حرف": "markdown_it.parser_inline.ParserInline.add_terminator_char",
    "ماركداون_ات_بارسير_ينلين_بارسير_ينلين_بارس": "markdown_it.parser_inline.ParserInline.parse",
    "ماركداون_ات_بارسير_ينلين_بارسير_ينلين_توكينيز": "markdown_it.parser_inline.ParserInline.tokenize",
    "ماركداون_ات_بارسير_ينلين_بارسير_ينلين_سكيب_توكين": "markdown_it.parser_inline.ParserInline.skipToken",
    "ماركداون_ات_بريسيتس_افتراضي_ماك": "markdown_it.presets.default.make",
    "ماركداون_ات_بريسيتس_جفم_ليك": "markdown_it.presets.gfm_like",
    "ماركداون_ات_بريسيتس_جفم_ليك_2": "markdown_it.presets.gfm_like2",
    "ماركداون_ات_بريسيتس_جفم_ليك_2_ماك": "markdown_it.presets.gfm_like2.make",
    "ماركداون_ات_بريسيتس_جفم_ليك_ماك": "markdown_it.presets.gfm_like.make",
    "ماركداون_ات_بريسيتس_زيرو_ماك": "markdown_it.presets.zero.make",
    "ماركداون_ات_بريسيتس_كومونمارك_ماك": "markdown_it.presets.commonmark.make",
    "ماركداون_ات_تري_سينتاكس_تري_نود": "markdown_it.tree.SyntaxTreeNode",
    "ماركداون_ات_تري_سينتاكس_تري_نود_إلى_توكينس": "markdown_it.tree.SyntaxTreeNode.to_tokens",
    "ماركداون_ات_تري_سينتاكس_تري_نود_اتر_جلب": "markdown_it.tree.SyntaxTreeNode.attrGet",
    "ماركداون_ات_تري_سينتاكس_تري_نود_بريتي": "markdown_it.tree.SyntaxTreeNode.pretty",
    "ماركداون_ات_تري_سينتاكس_تري_نود_والك": "markdown_it.tree.SyntaxTreeNode.walk",
    "ماركداون_ات_توكين_توكين": "markdown_it.token.Token",
    "ماركداون_ات_توكين_توكين_اتر_اربط": "markdown_it.token.Token.attrJoin",
    "ماركداون_ات_توكين_توكين_اتر_بوش": "markdown_it.token.Token.attrPush",
    "ماركداون_ات_توكين_توكين_اتر_جلب": "markdown_it.token.Token.attrGet",
    "ماركداون_ات_توكين_توكين_اتر_ضبط": "markdown_it.token.Token.attrSet",
    "ماركداون_ات_توكين_توكين_اتر_عناصر": "markdown_it.token.Token.attrItems",
    "ماركداون_ات_توكين_توكين_اتر_فهرس": "markdown_it.token.Token.attrIndex",
    "ماركداون_ات_توكين_توكين_اس_قاموس": "markdown_it.token.Token.as_dict",
    "ماركداون_ات_توكين_توكين_انسخ": "markdown_it.token.Token.copy",
    "ماركداون_ات_توكين_توكين_فروم_قاموس": "markdown_it.token.Token.from_dict",
    "ماركداون_ات_توكين_كونفيرت_اترس": "markdown_it.token.convert_attrs",
    "ماركداون_ات_رولير_حالة_أساس": "markdown_it.ruler.StateBase",
    "ماركداون_ات_رولير_رول": "markdown_it.ruler.Rule",
    "ماركداون_ات_رولير_رول_خيارات_نوع": "markdown_it.ruler.RuleOptionsType",
    "ماركداون_ات_رولير_رولير": "markdown_it.ruler.Ruler",
    "ماركداون_ات_رولير_رولير_بعد": "markdown_it.ruler.Ruler.after",
    "ماركداون_ات_رولير_رولير_بوش": "markdown_it.ruler.Ruler.push",
    "ماركداون_ات_رولير_رولير_جلب_اكتيف_روليس": "markdown_it.ruler.Ruler.get_active_rules",
    "ماركداون_ات_رولير_رولير_جلب_روليس": "markdown_it.ruler.Ruler.getRules",
    "ماركداون_ات_رولير_رولير_جلب_كل_روليس": "markdown_it.ruler.Ruler.get_all_rules",
    "ماركداون_ات_رولير_رولير_ديسابل": "markdown_it.ruler.Ruler.disable",
    "ماركداون_ات_رولير_رولير_عند": "markdown_it.ruler.Ruler.at",
    "ماركداون_ات_رولير_رولير_قبل": "markdown_it.ruler.Ruler.before",
    "ماركداون_ات_رولير_رولير_ينابل": "markdown_it.ruler.Ruler.enable",
    "ماركداون_ات_رولير_رولير_ينابل_فقط": "markdown_it.ruler.Ruler.enableOnly",
    "ماركداون_ات_روليس_بلوك_حالة_بلوك_حالة_بلوك": "markdown_it.rules_block.state_block.StateBlock",
    "ماركداون_ات_روليس_بلوك_حالة_بلوك_حالة_بلوك_بوش": "markdown_it.rules_block.state_block.StateBlock.push",
    "ماركداون_ات_روليس_بلوك_حالة_بلوك_حالة_بلوك_جلب_أسطر": "markdown_it.rules_block.state_block.StateBlock.getLines",
    "ماركداون_ات_روليس_بلوك_حالة_بلوك_حالة_بلوك_سكيب_تشارس": "markdown_it.rules_block.state_block.StateBlock.skipChars",
    "ماركداون_ات_روليس_بلوك_حالة_بلوك_حالة_بلوك_سكيب_تشارس_باك": "markdown_it.rules_block.state_block.StateBlock.skipCharsBack",
    "ماركداون_ات_روليس_بلوك_حالة_بلوك_حالة_بلوك_سكيب_تشارس_نص": "markdown_it.rules_block.state_block.StateBlock.skipCharsStr",
    "ماركداون_ات_روليس_بلوك_حالة_بلوك_حالة_بلوك_سكيب_تشارس_نص_باك": "markdown_it.rules_block.state_block.StateBlock.skipCharsStrBack",
    "ماركداون_ات_روليس_بلوك_حالة_بلوك_حالة_بلوك_سكيب_سباسيس": "markdown_it.rules_block.state_block.StateBlock.skipSpaces",
    "ماركداون_ات_روليس_بلوك_حالة_بلوك_حالة_بلوك_سكيب_سباسيس_باك": "markdown_it.rules_block.state_block.StateBlock.skipSpacesBack",
    "ماركداون_ات_روليس_بلوك_حالة_بلوك_حالة_بلوك_سكيب_يمبتي_أسطر": "markdown_it.rules_block.state_block.StateBlock.skipEmptyLines",
    "ماركداون_ات_روليس_بلوك_حالة_بلوك_حالة_بلوك_هل_كود_بلوك": "markdown_it.rules_block.state_block.StateBlock.is_code_block",
    "ماركداون_ات_روليس_بلوك_حالة_بلوك_حالة_بلوك_هل_يمبتي": "markdown_it.rules_block.state_block.StateBlock.isEmpty",
    "ماركداون_ات_روليس_بلوك_قائمة_سكيب_بوليت_قائمة_ماركير": "markdown_it.rules_block.list.skipBulletListMarker",
    "ماركداون_ات_روليس_بلوك_قائمة_سكيب_ورديريد_قائمة_ماركير": "markdown_it.rules_block.list.skipOrderedListMarker",
    "ماركداون_ات_روليس_بلوك_قائمة_قائمة_بلوك": "markdown_it.rules_block.list.list_block",
    "ماركداون_ات_روليس_بلوك_قائمة_مارك_تيغت_باراجرافس": "markdown_it.rules_block.list.markTightParagraphs",
    "ماركداون_ات_روليس_كور_حالة_كور_حالة_كور": "markdown_it.rules_core.state_core.StateCore",
    "ماركداون_ات_روليس_كور_ريبلاسيمينتس_ريبلاك": "markdown_it.rules_core.replacements.replace",
    "ماركداون_ات_روليس_كور_ريبلاسيمينتس_ريبلاك_رار": "markdown_it.rules_core.replacements.replace_rare",
    "ماركداون_ات_روليس_كور_ريبلاسيمينتس_ريبلاك_سكوبيد": "markdown_it.rules_core.replacements.replace_scoped",
    "ماركداون_ات_روليس_كور_ريبلاسيمينتس_ريبلاك_فن": "markdown_it.rules_core.replacements.replaceFn",
    "ماركداون_ات_روليس_ينلين_باكتيكس_باكتيك": "markdown_it.rules_inline.backticks.backtick",
    "ماركداون_ات_روليس_ينلين_بالانك_أزواج_بروسيس_ديليميتيرس": "markdown_it.rules_inline.balance_pairs.processDelimiters",
    "ماركداون_ات_روليس_ينلين_بالانك_أزواج_لينك_أزواج": "markdown_it.rules_inline.balance_pairs.link_pairs",
    "ماركداون_ات_روليس_ينلين_حالة_ينلين_حالة_ينلين": "markdown_it.rules_inline.state_inline.StateInline",
    "ماركداون_ات_روليس_ينلين_حالة_ينلين_حالة_ينلين_بوش": "markdown_it.rules_inline.state_inline.StateInline.push",
    "ماركداون_ات_روليس_ينلين_حالة_ينلين_حالة_ينلين_بوش_بيندينج": "markdown_it.rules_inline.state_inline.StateInline.pushPending",
    "ماركداون_ات_روليس_ينلين_حالة_ينلين_حالة_ينلين_سكان_ديليمس": "markdown_it.rules_inline.state_inline.StateInline.scanDelims",
    "ماركداون_ات_روليس_ينلين_حالة_ينلين_ديليميتير": "markdown_it.rules_inline.state_inline.Delimiter",
    "ماركداون_ات_روليس_ينلين_حالة_ينلين_سكانيد": "markdown_it.rules_inline.state_inline.Scanned",
    "ماركداون_ات_روليس_ينلين_ستريكيثراوغ_بوست_بروسيس": "markdown_it.rules_inline.strikethrough.postProcess",
    "ماركداون_ات_روليس_ينلين_ستريكيثراوغ_توكينيز": "markdown_it.rules_inline.strikethrough.tokenize",
    "ماركداون_ات_روليس_ينلين_يمفاسيس_بوست_بروسيس": "markdown_it.rules_inline.emphasis.postProcess",
    "ماركداون_ات_روليس_ينلين_يمفاسيس_توكينيز": "markdown_it.rules_inline.emphasis.tokenize",
    "ماركداون_ات_رينديرير_رينديرير_HTML": "markdown_it.renderer.RendererHTML",
    "ماركداون_ات_رينديرير_رينديرير_HTML_ريندير": "markdown_it.renderer.RendererHTML.render",
    "ماركداون_ات_رينديرير_رينديرير_HTML_ريندير_اترس": "markdown_it.renderer.RendererHTML.renderAttrs",
    "ماركداون_ات_رينديرير_رينديرير_HTML_ريندير_توكين": "markdown_it.renderer.RendererHTML.renderToken",
    "ماركداون_ات_رينديرير_رينديرير_HTML_ريندير_ينلين": "markdown_it.renderer.RendererHTML.renderInline",
    "ماركداون_ات_رينديرير_رينديرير_HTML_ريندير_ينلين_اس_نص": "markdown_it.renderer.RendererHTML.renderInlineAsText",
    "ماركداون_ات_رينديرير_رينديرير_HTML_سوفتبريك": "markdown_it.renderer.RendererHTML.softbreak",
    "ماركداون_ات_رينديرير_رينديرير_HTML_فينك": "markdown_it.renderer.RendererHTML.fence",
    "ماركداون_ات_رينديرير_رينديرير_HTML_قائمة_عنصر_افتح": "markdown_it.renderer.RendererHTML.list_item_open",
    "ماركداون_ات_رينديرير_رينديرير_HTML_كود_بلوك": "markdown_it.renderer.RendererHTML.code_block",
    "ماركداون_ات_رينديرير_رينديرير_HTML_كود_ينلين": "markdown_it.renderer.RendererHTML.code_inline",
    "ماركداون_ات_رينديرير_رينديرير_HTML_نص": "markdown_it.renderer.RendererHTML.text",
    "ماركداون_ات_رينديرير_رينديرير_HTML_هاردبريك": "markdown_it.renderer.RendererHTML.hardbreak",
    "ماركداون_ات_رينديرير_رينديرير_HTML_هتمل_بلوك": "markdown_it.renderer.RendererHTML.html_block",
    "ماركداون_ات_رينديرير_رينديرير_HTML_هتمل_ينلين": "markdown_it.renderer.RendererHTML.html_inline",
    "ماركداون_ات_رينديرير_رينديرير_HTML_يماج": "markdown_it.renderer.RendererHTML.image",
    "ماركداون_ات_رينديرير_رينديرير_بروتوكول": "markdown_it.renderer.RendererProtocol",
    "ماركداون_ات_رينديرير_رينديرير_بروتوكول_ريندير": "markdown_it.renderer.RendererProtocol.render",
    "ماركداون_ات_كلي_بارس_بارس_ارجس": "markdown_it.cli.parse.parse_args",
    "ماركداون_ات_كلي_بارس_برينت_هيدينج": "markdown_it.cli.parse.print_heading",
    "ماركداون_ات_كلي_بارس_كونفيرت": "markdown_it.cli.parse.convert",
    "ماركداون_ات_كلي_بارس_كونفيرت_ستدين": "markdown_it.cli.parse.convert_stdin",
    "ماركداون_ات_كلي_بارس_كونفيرت_ملف": "markdown_it.cli.parse.convert_file",
    "ماركداون_ات_كلي_بارس_مين": "markdown_it.cli.parse.main",
    "ماركداون_ات_كلي_بارس_ينتيراكتيف": "markdown_it.cli.parse.interactive",
    "ماركداون_ات_كومون_نورماليز_ورل_فاليدات_لينك": "markdown_it.common.normalize_url.validateLink",
    "ماركداون_ات_كومون_نورماليز_ورل_نورماليز_لينك": "markdown_it.common.normalize_url.normalizeLink",
    "ماركداون_ات_كومون_نورماليز_ورل_نورماليز_لينك_نص": "markdown_it.common.normalize_url.normalizeLinkText",
    "ماركداون_ات_كومون_وتيلس_اري_ريبلاك_عند": "markdown_it.common.utils.arrayReplaceAt",
    "ماركداون_ات_كومون_وتيلس_حرف_كود_عند": "markdown_it.common.utils.charCodeAt",
    "ماركداون_ات_كومون_وتيلس_حرف_نص_عند": "markdown_it.common.utils.charStrAt",
    "ماركداون_ات_كومون_وتيلس_ريبلاك_ينتيتي_باتيرن": "markdown_it.common.utils.replaceEntityPattern",
    "ماركداون_ات_كومون_وتيلس_ستريب_يسكاب": "markdown_it.common.utils.stripEscape",
    "ماركداون_ات_كومون_وتيلس_فروم_كود_بوينت": "markdown_it.common.utils.fromCodePoint",
    "ماركداون_ات_كومون_وتيلس_نورماليز_ريفيرينك": "markdown_it.common.utils.normalizeReference",
    "ماركداون_ات_كومون_وتيلس_هل_بونكت_حرف": "markdown_it.common.utils.isPunctChar",
    "ماركداون_ات_كومون_وتيلس_هل_سباك": "markdown_it.common.utils.isSpace",
    "ماركداون_ات_كومون_وتيلس_هل_فاليد_ينتيتي_كود": "markdown_it.common.utils.isValidEntityCode",
    "ماركداون_ات_كومون_وتيلس_هل_لينك_أغلق": "markdown_it.common.utils.isLinkClose",
    "ماركداون_ات_كومون_وتيلس_هل_لينك_افتح": "markdown_it.common.utils.isLinkOpen",
    "ماركداون_ات_كومون_وتيلس_هل_مد_اسي_بونكت": "markdown_it.common.utils.isMdAsciiPunct",
    "ماركداون_ات_كومون_وتيلس_هل_نص_سباك": "markdown_it.common.utils.isStrSpace",
    "ماركداون_ات_كومون_وتيلس_هل_وهيت_سباك": "markdown_it.common.utils.isWhiteSpace",
    "ماركداون_ات_كومون_وتيلس_ونيسكاب_كل": "markdown_it.common.utils.unescapeAll",
    "ماركداون_ات_كومون_وتيلس_يسكاب_RE": "markdown_it.common.utils.escapeRE",
    "ماركداون_ات_كومون_وتيلس_يسكاب_هتمل": "markdown_it.common.utils.escapeHtml",
    "ماركداون_ات_مين_ماركدون_يت": "markdown_it.main.MarkdownIt",
    "ماركداون_ات_مين_ماركدون_يت_أضف_ريندير_رول": "markdown_it.main.MarkdownIt.add_render_rule",
    "ماركداون_ات_مين_ماركدون_يت_بارس": "markdown_it.main.MarkdownIt.parse",
    "ماركداون_ات_مين_ماركدون_يت_بارس_ينلين": "markdown_it.main.MarkdownIt.parseInline",
    "ماركداون_ات_مين_ماركدون_يت_جلب_اكتيف_روليس": "markdown_it.main.MarkdownIt.get_active_rules",
    "ماركداون_ات_مين_ماركدون_يت_جلب_كل_روليس": "markdown_it.main.MarkdownIt.get_all_rules",
    "ماركداون_ات_مين_ماركدون_يت_ديسابل": "markdown_it.main.MarkdownIt.disable",
    "ماركداون_ات_مين_ماركدون_يت_ريسيت_روليس": "markdown_it.main.MarkdownIt.reset_rules",
    "ماركداون_ات_مين_ماركدون_يت_ريندير": "markdown_it.main.MarkdownIt.render",
    "ماركداون_ات_مين_ماركدون_يت_ريندير_ينلين": "markdown_it.main.MarkdownIt.renderInline",
    "ماركداون_ات_مين_ماركدون_يت_ضبط": "markdown_it.main.MarkdownIt.set",
    "ماركداون_ات_مين_ماركدون_يت_فاليدات_لينك": "markdown_it.main.MarkdownIt.validateLink",
    "ماركداون_ات_مين_ماركدون_يت_كونفيجور": "markdown_it.main.MarkdownIt.configure",
    "ماركداون_ات_مين_ماركدون_يت_نورماليز_لينك": "markdown_it.main.MarkdownIt.normalizeLink",
    "ماركداون_ات_مين_ماركدون_يت_نورماليز_لينك_نص": "markdown_it.main.MarkdownIt.normalizeLinkText",
    "ماركداون_ات_مين_ماركدون_يت_وس": "markdown_it.main.MarkdownIt.use",
    "ماركداون_ات_مين_ماركدون_يت_ينابل": "markdown_it.main.MarkdownIt.enable",
    "ماركداون_ات_هيلبيرس_بارس_لينك_تيتل_بارس_لينك_تيتل": "markdown_it.helpers.parse_link_title.parseLinkTitle",
    "ماركداون_ات_هيلبيرس_بارس_لينك_ديستيناتيون_بارس_لينك_ديستيناتيون": "markdown_it.helpers.parse_link_destination.parseLinkDestination",
    "ماركداون_ات_هيلبيرس_بارس_لينك_لابيل_بارس_لينك_لابيل": "markdown_it.helpers.parse_link_label.parseLinkLabel",
    "ماركداون_ات_وتيلس_اقرأ_فيكستور_ملف": "markdown_it.utils.read_fixture_file",
    "ماركداون_ات_وتيلس_بريسيت_نوع": "markdown_it.utils.PresetType",
    "ماركداون_ات_وتيلس_خيارات_قاموس": "markdown_it.utils.OptionsDict",
    "ماركداون_ات_وتيلس_خيارات_نوع": "markdown_it.utils.OptionsType",
}

MARKDOWN_IT_CONSTS = {
    "ماركداون_ات_بارسير_بلوك_TYPE_تشيكينج": "markdown_it.parser_block.TYPE_CHECKING",
    "ماركداون_ات_بارسير_ينلين_TYPE_تشيكينج": "markdown_it.parser_inline.TYPE_CHECKING",
    "ماركداون_ات_رولير_TYPE_تشيكينج": "markdown_it.ruler.TYPE_CHECKING",
    "ماركداون_ات_روليس_بلوك_حالة_بلوك_TYPE_تشيكينج": "markdown_it.rules_block.state_block.TYPE_CHECKING",
    "ماركداون_ات_روليس_كور_حالة_كور_TYPE_تشيكينج": "markdown_it.rules_core.state_core.TYPE_CHECKING",
    "ماركداون_ات_روليس_ينلين_حالة_ينلين_TYPE_تشيكينج": "markdown_it.rules_inline.state_inline.TYPE_CHECKING",
    "ماركداون_ات_كومون_هتمل_ري_HTML_OPEN_CLOSE_TAG_STR": "markdown_it.common.html_re.HTML_OPEN_CLOSE_TAG_STR",
    "ماركداون_ات_كومون_وتيلس_يسكابابل": "markdown_it.common.utils.ESCAPABLE",
    "ماركداون_ات_وتيلس_TYPE_تشيكينج": "markdown_it.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['markdown_it', 'markdown_it.cli.parse', 'markdown_it.common.html_re', 'markdown_it.common.normalize_url', 'markdown_it.common.utils', 'markdown_it.helpers.parse_link_destination', 'markdown_it.helpers.parse_link_label', 'markdown_it.helpers.parse_link_title', 'markdown_it.main', 'markdown_it.parser_block', 'markdown_it.parser_core', 'markdown_it.parser_inline', 'markdown_it.presets', 'markdown_it.presets.commonmark', 'markdown_it.presets.default', 'markdown_it.presets.zero', 'markdown_it.renderer', 'markdown_it.ruler', 'markdown_it.rules_block.blockquote', 'markdown_it.rules_block.code', 'markdown_it.rules_block.fence', 'markdown_it.rules_block.heading', 'markdown_it.rules_block.hr', 'markdown_it.rules_block.html_block', 'markdown_it.rules_block.lheading', 'markdown_it.rules_block.list', 'markdown_it.rules_block.paragraph', 'markdown_it.rules_block.reference', 'markdown_it.rules_block.state_block', 'markdown_it.rules_block.table', 'markdown_it.rules_core.block', 'markdown_it.rules_core.inline', 'markdown_it.rules_core.linkify', 'markdown_it.rules_core.normalize', 'markdown_it.rules_core.replacements', 'markdown_it.rules_core.smartquotes', 'markdown_it.rules_core.state_core', 'markdown_it.rules_core.text_join', 'markdown_it.rules_inline.autolink', 'markdown_it.rules_inline.backticks', 'markdown_it.rules_inline.balance_pairs', 'markdown_it.rules_inline.emphasis', 'markdown_it.rules_inline.entity', 'markdown_it.rules_inline.escape', 'markdown_it.rules_inline.fragments_join', 'markdown_it.rules_inline.html_inline', 'markdown_it.rules_inline.image', 'markdown_it.rules_inline.link', 'markdown_it.rules_inline.linkify', 'markdown_it.rules_inline.newline', 'markdown_it.rules_inline.state_inline', 'markdown_it.rules_inline.strikethrough', 'markdown_it.rules_inline.text', 'markdown_it.token', 'markdown_it.tree', 'markdown_it.utils']
IMPORT_CHECK = r"(?<![\w.])(?:markdown_it)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MARKDOWN_IT_HELP = [
    "# markdown_it - محلل ماركداون",
]

_MARKDOWN_IT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _markdown_it_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MARKDOWN_IT_CONSTS:
        return MARKDOWN_IT_CONSTS[word]
    if word in MARKDOWN_IT_FUNCS:
        return MARKDOWN_IT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MARKDOWN_IT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MARKDOWN_IT_TOKEN.sub(_markdown_it_replace, text)
