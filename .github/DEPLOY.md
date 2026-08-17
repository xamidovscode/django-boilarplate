# Serverni SSH deploy key bilan sozlash

`deploy.yml` workflow serverga SSH orqali kirib `git fetch`/`git reset --hard origin/main`
qiladi. Buning uchun serverdagi repo GitHub'ga **SSH deploy key** orqali (token so'ramasdan)
ulangan bo'lishi kerak. Quyidagi qadamlarni serverda **bir marta** bajarish kifoya.

## 1. Serverda maxsus SSH kalit yaratish

```bash
ssh-keygen -t ed25519 -C "deploy-ems-core-backend" -f ~/.ssh/ems_deploy_key -N ""
```

## 2. Public kalitni ko'rish va nusxalash

```bash
cat ~/.ssh/ems_deploy_key.pub
```

## 3. GitHub'da Deploy key sifatida qo'shish

Repo → **Settings → Deploy keys → Add deploy key**:
- Title: `deploy-server`
- Key: 2-qadamdagi public key matnini joylashtiring
- **"Allow write access"ni belgilamang** — faqat `pull` qilinadi, write kerak emas

## 4. SSH config: github.com uchun shu kalitni ishlatish

```bash
cat >> ~/.ssh/config <<'EOF'
Host github.com
    HostName github.com
    User git
    IdentityFile ~/.ssh/ems_deploy_key
    IdentitiesOnly yes
EOF
chmod 600 ~/.ssh/config
```

## 5. Repo remote'ini HTTPS'dan SSH'ga o'zgartirish

```bash
cd /home/ubuntu/ems-core-backend
git remote set-url origin git@github.com:team-500/ems-core-back.git
```

## 6. Tekshirish

```bash
ssh -T git@github.com
# "Hi <repo>! You've successfully authenticated, but GitHub does not provide shell access." chiqishi kerak

git fetch origin main
# Token/parol so'ramasdan ishlashi kerak
```

Shundan so'ng `main` branchga push qilinganda `deploy.yml` workflow xatosiz ishlaydi.

## 7. GitHub Secrets (Settings → Secrets and variables → Actions)

| Nomi | Qiymati |
|---|---|
| `SSH_HOST` | Server IP manzili |
| `SSH_USERNAME` | `ubuntu` |
| `SSH_PASSWORD` | `ubuntu` foydalanuvchisining SSH paroli |
| `TELEGRAM_BOT_TOKEN` | @BotFather'dan olingan bot tokeni |

Deploy natijasi (muvaffaqiyatli ✅ / xato ❌) avtomatik ravishda Telegram chat'ga
(`-1004466512425`) yuboriladi — bot shu chat'ga avvaldan qo'shilgan va admin/xabar
yozish huquqiga ega bo'lishi kerak.
