"""مولّد تلقائياً — مكتبة torchsr لـ APL.

مكتبة torchsr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية torchsr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TORCHSR_FUNCS = {
    "تورتشسر_ترانسفورمس_ترانسفورمس_إلى_PIL_يماج": "torchsr.transforms.transforms.ToPILImage",
    "تورتشسر_ترانسفورمس_ترانسفورمس_إلى_تينسور": "torchsr.transforms.transforms.ToTensor",
    "تورتشسر_ترانسفورمس_ترانسفورمس_إلى_صف": "torchsr.transforms.transforms.to_tuple",
    "تورتشسر_ترانسفورمس_ترانسفورمس_ابلي_كل": "torchsr.transforms.transforms.apply_all",
    "تورتشسر_ترانسفورمس_ترانسفورمس_احذف_نومبي": "torchsr.transforms.transforms.remove_numpy",
    "تورتشسر_ترانسفورمس_ترانسفورمس_ادجوست_إلى_سكال": "torchsr.transforms.transforms.AdjustToScale",
    "تورتشسر_ترانسفورمس_ترانسفورمس_ادجوست_إلى_سكال_فوروارد": "torchsr.transforms.transforms.AdjustToScale.forward",
    "تورتشسر_ترانسفورمس_ترانسفورمس_بارام_إلى_صف": "torchsr.transforms.transforms.param_to_tuple",
    "تورتشسر_ترانسفورمس_ترانسفورمس_تشيك_حجم_فاليد": "torchsr.transforms.transforms.check_size_valid",
    "تورتشسر_ترانسفورمس_ترانسفورمس_جاوسيان_بلور": "torchsr.transforms.transforms.GaussianBlur",
    "تورتشسر_ترانسفورمس_ترانسفورمس_جاوسيان_بلور_فوروارد": "torchsr.transforms.transforms.GaussianBlur.forward",
    "تورتشسر_ترانسفورمس_ترانسفورمس_جلب_كروب_بارامس": "torchsr.transforms.transforms.get_crop_params",
    "تورتشسر_ترانسفورمس_ترانسفورمس_جلب_يماج_حجم": "torchsr.transforms.transforms.get_image_size",
    "تورتشسر_ترانسفورمس_ترانسفورمس_روت_90": "torchsr.transforms.transforms.rot90",
    "تورتشسر_ترانسفورمس_ترانسفورمس_سماليست_يماج": "torchsr.transforms.transforms.smallest_image",
    "تورتشسر_ترانسفورمس_ترانسفورمس_سينتير_كروب": "torchsr.transforms.transforms.CenterCrop",
    "تورتشسر_ترانسفورمس_ترانسفورمس_سينتير_كروب_فوروارد": "torchsr.transforms.transforms.CenterCrop.forward",
    "تورتشسر_ترانسفورمس_ترانسفورمس_عشوائي_فليب_تورن": "torchsr.transforms.transforms.RandomFlipTurn",
    "تورتشسر_ترانسفورمس_ترانسفورمس_عشوائي_فليب_تورن_فوروارد": "torchsr.transforms.transforms.RandomFlipTurn.forward",
    "تورتشسر_ترانسفورمس_ترانسفورمس_عشوائي_فيرتيكال_فليب": "torchsr.transforms.transforms.RandomVerticalFlip",
    "تورتشسر_ترانسفورمس_ترانسفورمس_عشوائي_فيرتيكال_فليب_فوروارد": "torchsr.transforms.transforms.RandomVerticalFlip.forward",
    "تورتشسر_ترانسفورمس_ترانسفورمس_عشوائي_كروب": "torchsr.transforms.transforms.RandomCrop",
    "تورتشسر_ترانسفورمس_ترانسفورمس_عشوائي_كروب_فوروارد": "torchsr.transforms.transforms.RandomCrop.forward",
    "تورتشسر_ترانسفورمس_ترانسفورمس_عشوائي_هوريزونتال_فليب": "torchsr.transforms.transforms.RandomHorizontalFlip",
    "تورتشسر_ترانسفورمس_ترانسفورمس_عشوائي_هوريزونتال_فليب_فوروارد": "torchsr.transforms.transforms.RandomHorizontalFlip.forward",
    "تورتشسر_ترانسفورمس_ترانسفورمس_عشوائي_ونيفورم": "torchsr.transforms.transforms.random_uniform",
    "تورتشسر_ترانسفورمس_ترانسفورمس_عشوائي_ونيفورم_لاشيء": "torchsr.transforms.transforms.random_uniform_none",
    "تورتشسر_ترانسفورمس_ترانسفورمس_كروب": "torchsr.transforms.transforms.crop",
    "تورتشسر_ترانسفورمس_ترانسفورمس_كولور_تذبذب": "torchsr.transforms.transforms.ColorJitter",
    "تورتشسر_ترانسفورمس_ترانسفورمس_كولور_تذبذب_ابلي_تذبذب": "torchsr.transforms.transforms.ColorJitter.apply_jitter",
    "تورتشسر_ترانسفورمس_ترانسفورمس_كولور_تذبذب_جلب_بارامس": "torchsr.transforms.transforms.ColorJitter.get_params",
    "تورتشسر_ترانسفورمس_ترانسفورمس_كولور_تذبذب_فوروارد": "torchsr.transforms.transforms.ColorJitter.forward",
    "تورتشسر_ترانسفورمس_ترانسفورمس_كومبوس": "torchsr.transforms.transforms.Compose",
    "تورتشسر_داتاسيتس_بينتشماركس_B100": "torchsr.datasets.benchmarks.B100",
    "تورتشسر_داتاسيتس_بينتشماركس_ضبط_14": "torchsr.datasets.benchmarks.Set14",
    "تورتشسر_داتاسيتس_بينتشماركس_ضبط_5": "torchsr.datasets.benchmarks.Set5",
    "تورتشسر_داتاسيتس_بينتشماركس_وربان_100": "torchsr.datasets.benchmarks.Urban100",
    "تورتشسر_داتاسيتس_ديف_2_ك_ديف_2_K": "torchsr.datasets.div2k.Div2K",
    "تورتشسر_داتاسيتس_ريدس_REDS": "torchsr.datasets.reds.REDS",
    "تورتشسر_داتاسيتس_ريلسر_ريل_S_رف_3": "torchsr.datasets.realsr.RealSRv3",
    "تورتشسر_داتاسيتس_ريلسر_ريل_S_رف_3_قائمة_سامبليس": "torchsr.datasets.realsr.RealSRv3.list_samples",
    "تورتشسر_داتاسيتس_ريلسر_ريل_S_رف_3_قائمة_سامبليس_ريلسر": "torchsr.datasets.realsr.RealSRv3.list_samples_realsr",
    "تورتشسر_داتاسيتس_ريلسر_ريل_S_رف_3_ينيت_سامبليس": "torchsr.datasets.realsr.RealSRv3.init_samples",
    "تورتشسر_داتاسيتس_فليكر_2_ك_فليكر_2_K": "torchsr.datasets.flickr2k.Flickr2K",
    "تورتشسر_داتاسيتس_كومون_بيل_لودير": "torchsr.datasets.common.pil_loader",
    "تورتشسر_داتاسيتس_كومون_فولدير": "torchsr.datasets.common.Folder",
    "تورتشسر_داتاسيتس_كومون_فولدير_جلب_ور_إنشاء_بريديكود": "torchsr.datasets.common.Folder.get_or_create_predecode",
    "تورتشسر_داتاسيتس_كومون_فولدير_حسب_دير": "torchsr.datasets.common.FolderByDir",
    "تورتشسر_داتاسيتس_كومون_فولدير_حسب_دير_جلب_تراكس": "torchsr.datasets.common.FolderByDir.get_tracks",
    "تورتشسر_داتاسيتس_كومون_فولدير_حسب_دير_جلب_دير": "torchsr.datasets.common.FolderByDir.get_dir",
    "تورتشسر_داتاسيتس_كومون_فولدير_حسب_دير_جلب_سبليتس": "torchsr.datasets.common.FolderByDir.get_splits",
    "تورتشسر_داتاسيتس_كومون_فولدير_حسب_دير_دونلود": "torchsr.datasets.common.FolderByDir.download",
    "تورتشسر_داتاسيتس_كومون_فولدير_حسب_دير_قائمة_سامبليس": "torchsr.datasets.common.FolderByDir.list_samples",
    "تورتشسر_داتاسيتس_كومون_فولدير_حسب_دير_يملك_قسّم": "torchsr.datasets.common.FolderByDir.has_split",
    "تورتشسر_داتاسيتس_كومون_فولدير_حسب_دير_ينيت_سامبليس": "torchsr.datasets.common.FolderByDir.init_samples",
    "تورتشسر_موديلس_ديريكت_بيكوبيك": "torchsr.models.direct.bicubic",
    "تورتشسر_موديلس_ديريكت_بيلينير": "torchsr.models.direct.bilinear",
    "تورتشسر_موديلس_ديريكت_نيريست": "torchsr.models.direct.nearest",
    "تورتشسر_موديلس_نيناسر_اتينتيون_بلوك": "torchsr.models.ninasr.AttentionBlock",
    "تورتشسر_موديلس_نيناسر_اتينتيون_بلوك_فوروارد": "torchsr.models.ninasr.AttentionBlock.forward",
    "تورتشسر_موديلس_نيناسر_ريس_بلوك": "torchsr.models.ninasr.ResBlock",
    "تورتشسر_موديلس_نيناسر_ريس_بلوك_فوروارد": "torchsr.models.ninasr.ResBlock.forward",
    "تورتشسر_موديلس_نيناسر_ريسكال": "torchsr.models.ninasr.Rescale",
    "تورتشسر_موديلس_نيناسر_ريسكال_فوروارد": "torchsr.models.ninasr.Rescale.forward",
    "تورتشسر_موديلس_نيناسر_نينا_SR": "torchsr.models.ninasr.NinaSR",
    "تورتشسر_موديلس_نيناسر_نينا_SR_حمّل_بريترينيد": "torchsr.models.ninasr.NinaSR.load_pretrained",
    "تورتشسر_موديلس_نيناسر_نينا_SR_فوروارد": "torchsr.models.ninasr.NinaSR.forward",
    "تورتشسر_موديلس_نيناسر_نينا_SR_ماك_بودي": "torchsr.models.ninasr.NinaSR.make_body",
    "تورتشسر_موديلس_نيناسر_نينا_SR_ماك_ذيل": "torchsr.models.ninasr.NinaSR.make_tail",
    "تورتشسر_موديلس_نيناسر_نينا_SR_ماك_رأس": "torchsr.models.ninasr.NinaSR.make_head",
    "تورتشسر_موديلس_نيناسر_نيناسر_ب_0": "torchsr.models.ninasr.ninasr_b0",
    "تورتشسر_موديلس_نيناسر_نيناسر_ب_1": "torchsr.models.ninasr.ninasr_b1",
    "تورتشسر_موديلس_نيناسر_نيناسر_ب_2": "torchsr.models.ninasr.ninasr_b2",
    "تورتشسر_موديلس_وتيلس_تشوب_اند_فوروارد": "torchsr.models.utils.chop_and_forward",
    "تورتشسر_موديلس_وتيلس_تشوبيد_موديل": "torchsr.models.utils.ChoppedModel",
    "تورتشسر_موديلس_وتيلس_تشوبيد_موديل_فوروارد": "torchsr.models.utils.ChoppedModel.forward",
    "تورتشسر_موديلس_وتيلس_جلب_نوافذ": "torchsr.models.utils.get_windows",
    "تورتشسر_موديلس_وتيلس_ريبليكاتيون_باديد_موديل": "torchsr.models.utils.ReplicationPaddedModel",
    "تورتشسر_موديلس_وتيلس_ريبليكاتيون_باديد_موديل_فوروارد": "torchsr.models.utils.ReplicationPaddedModel.forward",
    "تورتشسر_موديلس_وتيلس_ريفليكتيون_باديد_موديل": "torchsr.models.utils.ReflectionPaddedModel",
    "تورتشسر_موديلس_وتيلس_ريفليكتيون_باديد_موديل_فوروارد": "torchsr.models.utils.ReflectionPaddedModel.forward",
    "تورتشسر_موديلس_وتيلس_زيرو_باديد_موديل": "torchsr.models.utils.ZeroPaddedModel",
    "تورتشسر_موديلس_وتيلس_زيرو_باديد_موديل_فوروارد": "torchsr.models.utils.ZeroPaddedModel.forward",
    "تورتشسر_موديلس_وتيلس_سيلف_ينسيمبل_موديل": "torchsr.models.utils.SelfEnsembleModel",
    "تورتشسر_موديلس_وتيلس_سيلف_ينسيمبل_موديل_فوروارد": "torchsr.models.utils.SelfEnsembleModel.forward",
    "تورتشسر_موديلس_وتيلس_سيلف_ينسيمبل_موديل_فوروارد_ترانسفورميد": "torchsr.models.utils.SelfEnsembleModel.forward_transformed",
    "تورتشسر_موديلس_وتيلس_شغّل_اند_احذف_حشو": "torchsr.models.utils.run_and_remove_pad",
    "تورتشسر_موديلس_وتيلس_ورابيد_موديل": "torchsr.models.utils.WrappedModel",
    "تورتشسر_موديلس_وتيلس_ورابيد_موديل_حالة_قاموس": "torchsr.models.utils.WrappedModel.state_dict",
    "تورتشسر_موديلس_وتيلس_ورابيد_موديل_حمّل_حالة_قاموس": "torchsr.models.utils.WrappedModel.load_state_dict",
}

TORCHSR_CONSTS = {
}

IMPORT_MODULES = ['torchsr', 'torchsr.datasets.benchmarks', 'torchsr.datasets.common', 'torchsr.datasets.div2k', 'torchsr.datasets.flickr2k', 'torchsr.datasets.realsr', 'torchsr.datasets.reds', 'torchsr.models.carn', 'torchsr.models.direct', 'torchsr.models.edsr', 'torchsr.models.ninasr', 'torchsr.models.rcan', 'torchsr.models.rdn', 'torchsr.models.utils', 'torchsr.models.vdsr', 'torchsr.transforms.transforms']
IMPORT_CHECK = r"(?<![\w.])(?:torchsr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TORCHSR_HELP = [
    "# torchsr - مكتبة torchsr للغة APL",
]

_TORCHSR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _torchsr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TORCHSR_CONSTS:
        return TORCHSR_CONSTS[word]
    if word in TORCHSR_FUNCS:
        return TORCHSR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TORCHSR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TORCHSR_TOKEN.sub(_torchsr_replace, text)
