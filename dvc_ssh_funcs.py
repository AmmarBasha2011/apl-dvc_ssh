"""مولّد تلقائياً — مكتبة dvc_ssh لـ APL.

مكتبة dvc_ssh للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dvc_ssh، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DVC_SSH_FUNCS = {
    "دفك_سش_SSH_ملف_سيستيم": "dvc_ssh.SSHFileSystem",
    "دفك_سش_SSH_ملف_سيستيم_فس": "dvc_ssh.SSHFileSystem.fs",
    "دفك_سش_SSH_ملف_سيستيم_وبلود_فوبج": "dvc_ssh.SSHFileSystem.upload_fobj",
    "دفك_سش_SSH_ملف_سيستيم_ونستريب_بروتوكول": "dvc_ssh.SSHFileSystem.unstrip_protocol",
    "دفك_سش_اسك_باسورد": "dvc_ssh.ask_password",
    "دفك_سش_سبيك_SSH_ملف_سيستيم": "dvc_ssh.spec.SSHFileSystem",
    "دفك_سش_سبيك_تمب_فنام": "dvc_ssh.spec.tmp_fname",
    "دفك_سش_كلينت_ينتيراكتيف_SSH_كلينت": "dvc_ssh.client.InteractiveSSHClient",
    "دفك_سش_كلينت_ينتيراكتيف_SSH_كلينت_باسورد_اوث_ريكويستيد": "dvc_ssh.client.InteractiveSSHClient.password_auth_requested",
    "دفك_سش_كلينت_ينتيراكتيف_SSH_كلينت_بوبليك_مفتاح_اوث_ريكويستيد": "dvc_ssh.client.InteractiveSSHClient.public_key_auth_requested",
    "دفك_سش_كلينت_ينتيراكتيف_SSH_كلينت_كبدينت_اوث_ريكويستيد": "dvc_ssh.client.InteractiveSSHClient.kbdint_auth_requested",
    "دفك_سش_كلينت_ينتيراكتيف_SSH_كلينت_كبدينت_تشالينج_ريسيفيد": "dvc_ssh.client.InteractiveSSHClient.kbdint_challenge_received",
    "دفك_سش_كلينت_ينتيراكتيف_SSH_كلينت_كونيكتيون_لوست": "dvc_ssh.client.InteractiveSSHClient.connection_lost",
    "دفك_سش_كلينت_ينتيراكتيف_SSH_كلينت_كونيكتيون_ماد": "dvc_ssh.client.InteractiveSSHClient.connection_made",
}

DVC_SSH_CONSTS = {
    "دفك_سش_SSH_ملف_سيستيم_PARAM_تشيكسوم": "dvc_ssh.SSHFileSystem.PARAM_CHECKSUM",
    "دفك_سش_كلينت_TYPE_تشيكينج": "dvc_ssh.client.TYPE_CHECKING",
}

IMPORT_MODULES = ['dvc_ssh', 'dvc_ssh.client', 'dvc_ssh.spec']
IMPORT_CHECK = r"(?<![\w.])(?:dvc_ssh)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DVC_SSH_HELP = [
    "# dvc_ssh - مكتبة dvc_ssh للغة APL",
]

_DVC_SSH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dvc_ssh_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DVC_SSH_CONSTS:
        return DVC_SSH_CONSTS[word]
    if word in DVC_SSH_FUNCS:
        return DVC_SSH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DVC_SSH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DVC_SSH_TOKEN.sub(_dvc_ssh_replace, text)
