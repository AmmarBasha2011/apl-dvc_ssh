# مكتبة dvc_ssh للغة APL

مكتبة dvc_ssh للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dvc_ssh`.

## التثبيت

```
عمار مكتبة تحميل dvc_ssh
```

أو من داخل مشروعك:

```apl
استورد dvc_ssh
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dvc_ssh`، فلازم تكون متسطبة:

```
pip install dvc-ssh
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 14، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دفك_سش_SSH_ملف_سيستيم` | `dvc_ssh.SSHFileSystem` | دالة |
| `دفك_سش_SSH_ملف_سيستيم_فس` | `dvc_ssh.SSHFileSystem.fs` | دالة |
| `دفك_سش_SSH_ملف_سيستيم_وبلود_فوبج` | `dvc_ssh.SSHFileSystem.upload_fobj` | دالة |
| `دفك_سش_SSH_ملف_سيستيم_ونستريب_بروتوكول` | `dvc_ssh.SSHFileSystem.unstrip_protocol` | دالة |
| `دفك_سش_اسك_باسورد` | `dvc_ssh.ask_password` | دالة |
| `دفك_سش_سبيك_SSH_ملف_سيستيم` | `dvc_ssh.spec.SSHFileSystem` | دالة |
| `دفك_سش_سبيك_تمب_فنام` | `dvc_ssh.spec.tmp_fname` | دالة |
| `دفك_سش_كلينت_ينتيراكتيف_SSH_كلينت` | `dvc_ssh.client.InteractiveSSHClient` | دالة |
| `دفك_سش_كلينت_ينتيراكتيف_SSH_كلينت_باسورد_اوث_ريكويستيد` | `dvc_ssh.client.InteractiveSSHClient.password_auth_requested` | دالة |
| `دفك_سش_كلينت_ينتيراكتيف_SSH_كلينت_بوبليك_مفتاح_اوث_ريكويستيد` | `dvc_ssh.client.InteractiveSSHClient.public_key_auth_requested` | دالة |
| `دفك_سش_كلينت_ينتيراكتيف_SSH_كلينت_كبدينت_اوث_ريكويستيد` | `dvc_ssh.client.InteractiveSSHClient.kbdint_auth_requested` | دالة |
| `دفك_سش_كلينت_ينتيراكتيف_SSH_كلينت_كبدينت_تشالينج_ريسيفيد` | `dvc_ssh.client.InteractiveSSHClient.kbdint_challenge_received` | دالة |
| `دفك_سش_كلينت_ينتيراكتيف_SSH_كلينت_كونيكتيون_لوست` | `dvc_ssh.client.InteractiveSSHClient.connection_lost` | دالة |
| `دفك_سش_كلينت_ينتيراكتيف_SSH_كلينت_كونيكتيون_ماد` | `dvc_ssh.client.InteractiveSSHClient.connection_made` | دالة |
| `دفك_سش_SSH_ملف_سيستيم_PARAM_تشيكسوم` | `dvc_ssh.SSHFileSystem.PARAM_CHECKSUM` | ثابت |
| `دفك_سش_كلينت_TYPE_تشيكينج` | `dvc_ssh.client.TYPE_CHECKING` | ثابت |
