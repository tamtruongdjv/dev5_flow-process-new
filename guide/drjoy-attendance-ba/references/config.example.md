# Config mẫu (BA / máy khác)

Copy các giá trị dưới vào ghi chú phiên làm việc hoặc env local. **Không** commit path máy cá nhân / token.

| Key | Mặc định (tương đối) | Ghi chú |
| --- | -------------------- | ------- |
| `SPEC_DIR` | `docs/specs` | Nơi ghi `at00xx.md` |
| `ASSETS_DIR` | `docs/specs/assets/{screen-id}` | Mockup `AT00xx_01.png`… |
| `WEB_SRC` | workspace `web-drjoy` (multi-root) | FE template + `ja.json` — **không** hard-code `C:\Users\...` |
| `BE_SRC` | workspace `service-attendance` | Rule BE khi cần |
| `I18N_JA` | `web-drjoy/src/assets/i18n/ja.json` | MSG JP nguyên văn |
| `VALIDATE` | `python <skill-dir>/scripts/validate_spec.py {spec}` | Bắt buộc trước bàn giao — `<skill-dir>` = chỗ cài skill (vd `drjoy-attendance-ba` hoặc `.cursor/skills/drjoy-attendance-ba`) |
| `FIGMA_PC_FILE_KEY` | `rgi1b93CBrpV1Grbb8mU63` | Master PC — `AT_勤怠機能_PC` |
| `FIGMA_MOBILE_FILE_KEY` | `oY3pvtk0bIOOtXLf0NIqoH` | Master Mobile — `AP_勤怠機能_Mobile` |

**Figma master URL (tham chiếu, không bắt buộc gửi lại mỗi GenSpec):**

- PC: `https://www.figma.com/design/rgi1b93CBrpV1Grbb8mU63/AT_勤怠機能_PC`
- Mobile: `https://www.figma.com/design/oY3pvtk0bIOOtXLf0NIqoH/AP_勤怠機能_Mobile`

Agent GenSpec dùng `fileKey` + Figma MCP; tìm frame theo tên `AT00xx`. PA chỉ gửi link/node khi override hoặc mockup nằm ngoài file master.

Skill path khi GenSpec local: `.cursor/skills/drjoy-attendance-ba/`  
Khi cài từ hub: `roles/comtor-ba/<ten.ho>/drjoy-attendance-ba/`
