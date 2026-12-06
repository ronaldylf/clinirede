# Guia de Visualização do Modelo BIM (.ifc) no Autodesk Viewer

Este projeto inclui a modelagem paramétrica aberta no padrão internacional **ISO 16739 (IFC4)** localizada no arquivo:
📁 `bim/clinica_cabeamento.ifc`

O modelo contém lajes, paredes, portas, escadas e os 26 espaços dos dois pavimentos; os 69 pontos (57 `IfcOutlet`, 8 câmeras e 4 APs), cada um com identificação e comprimento do enlace no conjunto de propriedades `CliniRede_Enlace`; as eletrocalhas, os racks 42U e 24U, os nobreaks, os shafts SH-A e SH-B com selagem corta-fogo e os cabos de backbone. O arquivo foi validado com o IfcOpenShell (esquema IFC4 e regras EXPRESS) sem erros e é gerado por `scripts/gerar_plantas_e_bim.py`.

---

## Como Visualizar Gratuitamente no Navegador (Sem Instalar Nada)

Para visualizar e navegar no modelo 3D sem precisar instalar programas pesados:

1. **Acesse o Autodesk Viewer:**
   Abra no seu navegador o site oficial: [https://viewer.autodesk.com/](https://viewer.autodesk.com/)
2. **Faça login ou crie uma conta gratuita:**
   O acesso é 100% gratuito (basta usar uma conta Google ou criar uma conta Autodesk gratuita em 30 segundos).
3. **Faça o upload do arquivo:**
   Clique em **"Upload new file"** e selecione o arquivo `bim/clinica_cabeamento.ifc` da sua máquina.
4. **Interaja com o Modelo 3D:**
   - **Girar / Orbitar:** Botão esquerdo do mouse para girar o prédio em 3D;
   - **Zoom:** Role o scroll do mouse;
   - **Corte de Seção (Sectioning):** Na barra inferior do visualizador, use a ferramenta de corte para fatiar o teto e enxergar a eletrocalha correndo no entreforro e os racks nas salas técnicas;
   - **Captura de Tela (Screenshots):** Você pode tirar prints em alta resolução dos ângulos que preferir para enriquecer ainda mais os slides da apresentação!

---

## Outras Opções de Visualizadores BIM Gratuitos para Desktop

Caso prefira instalar um software local:
- **BIMvision (Windows):** Visualizador IFC gratuito e muito rápido ([https://bimvision.eu/](https://bimvision.eu/));
- **Bonsai (Blender BIM):** permite consultar as propriedades de cada tomada ([https://bonsaibim.org/](https://bonsaibim.org/));
- **FreeCAD com módulo BIM (Windows/Linux/Mac):** Software CAD/BIM livre e de código aberto ([https://www.freecad.org/](https://www.freecad.org/));
- **Solibri Anywhere:** Visualizador de checagem e conferência de modelos IFC gratuito.
