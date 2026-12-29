# FND 发布素材核对

本清单记录对 Git blob SHA 的核对结果，便于公开发布前确认出处和适用许可。

| 范围 | 核对结果 |
| --- | --- |
| `Web/src/assets/iconfont/` 下的 TTF、WOFF、WOFF2 | 与 django-vue3-admin v3.0.3 对应文件一致 |
| `Web/src/assets/img/` 下的 headerImage.png、三个 menu-tree 图标 | 与 django-vue3-admin v3.0.3 对应文件一致 |
| login-bg.svg、login-icon-two.svg、login-main.svg | 与 django-vue3-admin v3.0.3 对应文件一致 |
| `Web/src/theme/fa/fonts/` 下的 SVG、TTF、WOFF、WOFF2 | 与 Font Awesome v4.7.0 对应文件一致 |
| logo-mini.svg | 与上游对应文件不同，需核对修改版来源 |
| favicon.png、1.jpg、登录与注册页的 admin.png 和 bg.jpg、系统首页 bg.jpg、后端默认头像 | 尚无足够的来源或再分发许可依据 |

发布前应核对 [django-vue3-admin 上游许可](https://github.com/huge-dream/django-vue3-admin/blob/v3.0.3/LICENSE) 与 [Font Awesome 4.7.0](https://github.com/FortAwesome/Font-Awesome/tree/v4.7.0) 的适用条款和声明。仓库现有的 Web/LICENSE 应保留。

待核实素材已存在于本地历史。仅在后续提交中删除这些文件，仍会公开可到达的历史版本。公开推送前需要解决授权范围以及历史发布范围。
