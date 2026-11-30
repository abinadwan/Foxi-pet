<div align="center">

# Foxi · فوكسي

**Un compañero de IA animado para ChatGPT Work**

<img src="../../mudaqqiq-idle-preview.gif" alt="Reposo" width="240">

[Descargar sprite V2](https://raw.githubusercontent.com/abinadwan/Foxi-pet/main/foxi-v2.png)

[English](../../README.md) · [العربية](./README.ar.md) · [简体中文](./README.zh-CN.md) · **Español** · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Português](./README.pt.md) · [Русский](./README.ru.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [हिन्दी](./README.hi.md) · [Türkçe](./README.tr.md) · [Bahasa Indonesia](./README.id.md)

</div>

## Acerca del proyecto

Foxi es un pequeño zorro animado y curioso para ChatGPT Work. Es un compañero visual, no un modelo de IA independiente, un complemento ni un motor de ejecución de tareas.

| Especificación | Valor |
| --- | --- |
| Versión del sprite | V2 |
| Formato | PNG transparente |
| Dimensiones | 1536 × 2288 píxeles |
| Tamaño del archivo | 3,117,916 bytes (aprox. 2,97 MiB) |
| Estados de animación | 9 |
| Direcciones de mirada | 16 |

## Instalación

### ChatGPT Work en la web

1. [foxi-v2.png](https://raw.githubusercontent.com/abinadwan/Foxi-pet/main/foxi-v2.png) — Descarga el PNG original sin cambiar su tamaño ni convertirlo.
2. [ChatGPT](https://chatgpt.com/) — Abre ChatGPT e inicia sesión.
3. Ve a los ajustes indicados abajo. **Settings → Personalization → Pet → Select pet → Upload pet**.
4. En el diálogo de carga, introduce Foxi como nombre, la descripción opcional de abajo y selecciona el archivo sprite.

   - **Pet name:** Foxi
   - **Pet description (optional):** Foxi es un zorro animado y juguetón para ChatGPT Work, creado por ABINADWAN, con nueve estados de animación y dieciséis direcciones de mirada.
   - **Sprite sheet:** `foxi-v2.png`

5. Pulsa Upload y selecciona Foxi en el selector de mascotas.
6. Abre un chat de Work compatible para ver la mascota.

> Compatibilidad: el diálogo observado durante el proyecto admite PNG o WebP transparentes de 1536 × 1872 (V1) o 1536 × 2288 (V2), hasta 20 MiB. Algunas versiones de la documentación oficial web solo indican V1. Comprueba que tu diálogo admite explícitamente V2; de lo contrario puede rechazar este archivo. No cambies su tamaño arbitrariamente. La disponibilidad depende de la cuenta, el espacio de trabajo y la interfaz. La instalación correcta no se ha verificado de forma independiente aquí.

No necesitas descomprimir ZIP, programar ni instalar complementos para cargar la mascota.

### Aplicación de escritorio de ChatGPT

Se recomienda la instalación local en escritorio. El mantenedor confirmó la carga local en Windows; los nuevos instaladores usan ese método. La carga en macOS aún no se ha probado. Descarga y revisa el script de tu sistema, abre PowerShell o Terminal en la carpeta de descarga y ejecuta el comando correspondiente. Reinicia la aplicación, selecciona Foxi en Settings → Pets si está disponible y usa /pet. No se sobrescriben mascotas existentes. Las instalaciones web y de escritorio pueden no sincronizarse.

Foxi se llamaba antes Mudaqqiq. El sprite principal ahora se llama `foxi-v2.png`; el ID local se conserva por compatibilidad. No se sobrescriben instalaciones existentes, que pueden mantener el nombre anterior.

- [Instalador de Windows](../../scripts/install-windows.ps1) — `.\install-windows.ps1`
- [Instalador de macOS](../../scripts/install-macos.sh) — `bash ./install-macos.sh`

[Instalación detallada y solución de problemas](../../docs/installation.md) · [OpenAI Pets](https://learn.chatgpt.com/docs/pets)

## Vistas previas

| Movimiento | Reposo |
| --- | --- |
| <img src="../../mudaqqiq-motion.gif" alt="Movimiento" width="320"> | <img src="../../mudaqqiq-idle-preview.gif" alt="Reposo" width="160"> |

- [Hoja de fotogramas](../../mudaqqiq-contact-sheet.png)
- [Dieciséis direcciones de mirada](../../mudaqqiq-directions.png)
- [Fotogramas estáticos](../../mudaqqiq-stills.png)
- [Hoja de sprites V2 completa](../../foxi-v2.png)

## Archivos del proyecto

Los siete archivos originales se han extraído a carpetas navegables; los ZIP siguen disponibles para descargar. Incluyen recursos finales, arte fuente, instrucciones de generación, fotogramas, vistas previas e informes de validación.

| Parte | Archivos extraídos | Archivo original |
| --- | --- | --- |
| 1 | [Explorar](../../extracted/mudaqqiq-project-01/) | [ZIP](../../mudaqqiq-project-01.zip) |
| 2 | [Explorar](../../extracted/mudaqqiq-project-02/) | [ZIP](../../mudaqqiq-project-02.zip) |
| 3 | [Explorar](../../extracted/mudaqqiq-project-03/) | [ZIP](../../mudaqqiq-project-03.zip) |
| 4 | [Explorar](../../extracted/mudaqqiq-project-04/) | [ZIP](../../mudaqqiq-project-04.zip) |
| 5 | [Explorar](../../extracted/mudaqqiq-project-05/) | [ZIP](../../mudaqqiq-project-05.zip) |
| 6 | [Explorar](../../extracted/mudaqqiq-project-06/) | [ZIP](../../mudaqqiq-project-06.zip) |
| 7 | [Explorar](../../extracted/mudaqqiq-project-07/) | [ZIP](../../mudaqqiq-project-07.zip) |

## Calidad y validación

[Informe local de calidad](../../mudaqqiq-quality.json)

El informe registra una validación correcta, sin errores y con advertencias sobre transiciones de mirada y transparencia. Abajo figura el SHA-256 del sprite validado. El informe no garantiza la aceptación por todos los clientes de ChatGPT.

```text
88d37e41fc4d77cc957d77679b05da3fc44a14b9fc2f02c3c338b454b3ff7aee
```

## Desarrollo y validación

Ejecuta estas comprobaciones de solo lectura desde la raíz del repositorio con Python 3. Verifican el PNG publicado, la suma de comprobación, los píxeles alfa, los metadatos de diseño y la correspondencia de los siete archivos con sus copias extraídas. No reproducen el control visual histórico ni prueban la instalación real.

```sh
python3 -m unittest discover -s tests -v
python3 scripts/validate_project.py
```

[Arquitectura](../../ARCHITECTURE.md) · [Registro de cambios](../../CHANGELOG.md) · [Contribuir](../../CONTRIBUTING.md) · [Accesibilidad](../../ACCESSIBILITY.md) · [Seguridad](../../SECURITY.md) · [Lista de publicación](../../docs/release-checklist.md)

## Licencia

El software original usa MIT; el arte original usa CC BY 4.0 cuando el creador tiene autoridad para licenciarlo. Consulta la información sobre licencia y atribución para conocer el alcance y las exclusiones de terceros. [Licencia y atribución](../../LICENSING.md).

## Solución de problemas

| Problema | Qué comprobar |
| --- | --- |
| Carga rechazada | Compatibilidad V2, dimensiones originales, formato PNG y límite de 20 MiB. |
| Falta la opción de mascota | Disponibilidad de Pets y Work para tu cuenta y espacio. |
| Animación no visible | Abre un chat Work compatible; en escritorio despierta la mascota y revisa los ajustes de movimiento reducido. |
| Archivo incorrecto | Descarga la hoja original, no un GIF ni un ZIP. |

## Créditos

Creado por [ABINADWAN](https://github.com/abinadwan).

Proyecto independiente de mascota personalizada; no es un producto oficial de OpenAI.

[Guía oficial de mascotas](https://learn.chatgpt.com/docs/pets) · [Informar de un problema](https://github.com/abinadwan/Foxi-pet/issues)
