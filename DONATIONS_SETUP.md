# Guia de Integração - Página de Doações com W3.CSS

## 📁 Estrutura Criada

```
.
├── static/
│   └── css/
│       └── donations.css         # CSS customizado para w33
├── templates/
│   └── donations.html            # Template HTML com W3.CSS
└── DONATIONS_SETUP.md            # Este arquivo
```

## 🎨 Características do Design

### Framework Utilizado
- **W3.CSS** - Framework CSS leve da W3Schools (responsivo e simples)
- **CSS Customizado** - Tema azul/verde/laranja com animações

### Cores Principais
- **Azul Escuro**: `#1a2332` (primária)
- **Azul Mais Escuro**: `#0f1620` (secundária)
- **Verde**: `#2ecc71` (acentos)
- **Laranja**: `#ff8c42` (acentos secundários)
- **Texto Claro**: `#ecf0f1`
- **Texto Cinza**: `#bdc3c7`

### Componentes Inclusos
✅ W3.CSS para grid responsivo (w3-row, w3-col)  
✅ Header com navbar W3.CSS  
✅ Seção Hero com animações suaves  
✅ Cards com efeitos hover  
✅ Formulário de doação completo  
✅ Botões com estilos gradient (verde e laranja)  
✅ Progress bar animada  
✅ Footer profissional  
✅ Responsividade automática (W3.CSS)  

### Animações
- `fadeInDown` - Entrada do topo
- `fadeInUp` - Entrada do fundo
- `slideInUp` - Deslize para cima
- `pulse` - Pulsação

## 🔧 Integração com Flask/FastAPI

### Para Flask:

```python
from flask import Flask, render_template

app = Flask(__name__, 
    template_folder='templates',
    static_folder='static')

@app.route('/')
@app.route('/doações')
def donations_page():
    return render_template('donations.html')

@app.route('/api/doações', methods=['POST'])
def create_donation():
    # Sua lógica aqui
    pass

if __name__ == '__main__':
    app.run(debug=True)
```

### Para FastAPI:

```python
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
@app.get("/doações")
async def donations_page():
    return FileResponse("templates/donations.html")

@app.post("/api/doações")
async def create_donation(donation_data: dict):
    # Sua lógica aqui
    pass
```

## 📚 Classes W3.CSS Utilizadas

## � Classes W3.CSS Utilizadas

| Classe | Função |
|--------|--------|
| `w3-bar` | Navbar horizontal |
| `w3-bar-item` | Item da navbar |
| `w3-button` | Botão padrão |
| `w3-card` | Card/caixa com sombra |
| `w3-container` | Container responsivo |
| `w3-row-padding` | Linha com padding entre colunas |
| `w3-col` | Coluna responsiva (s=small, m=medium, l=large) |
| `w3-input` | Input de formulário |
| `w3-text-*` | Classes de cor de texto (green, orange, etc) |
| `w3-margin-*` | Espaçamento (margin) |
| `w3-padding-*` | Espaçamento (padding) |
| `w3-center` | Centralizar texto |
| `w3-large`, `w3-xlarge` | Tamanhos de fonte |
| `w3-footer` | Footer |
| `w3-hide-small` | Esconder em telas pequenas |

## 🎯 Customização

### Alterar Cores Primárias
Edite as variáveis CSS no `<style>` do HTML:

```css
:root {
  --dark-blue: #1a2332;      /* Sua cor azul */
  --green: #2ecc71;          /* Sua cor verde */
  --orange: #ff8c42;         /* Sua cor laranja */
  --light-text: #ecf0f1;     /* Seu texto claro */
}
```

### Adicionar Novo Card
```html
<div class="w3-col m4 w3-margin-bottom">
  <div class="w3-card">
    <div class="card-icon">🎯</div>
    <h3>Seu Título</h3>
    <p>Sua descrição aqui</p>
  </div>
</div>
```

### Exemplos de Botões W3.CSS

```html
<!-- Botão Verde -->
<button class="w3-button btn-donate">Clique Aqui</button>

<!-- Botão Laranja -->
<button class="w3-button btn-secondary">Clique Aqui</button>

<!-- Botão Grande -->
<button class="w3-button btn-donate w3-large">Clique Aqui</button>

<!-- Botão Bloqueado -->
<button class="w3-button btn-donate w3-block">Clique Aqui</button>
```

### Grid Responsivo W3.CSS

```html
<!-- Linha com 3 colunas que se adapta -->
<div class="w3-row-padding">
  <div class="w3-col s12 m6 l4">
    <!-- s12 = 100% em mobile, m6 = 50% em tablet, l4 = 33% em desktop -->
  </div>
</div>
```

## 🎯 Dicas de Performance

1. **Minificar CSS** em produção
2. **Lazy Loading** para imagens
3. **Usar WebP** para formatos modernos
4. **Cache** de arquivos estáticos
5. **Compressão GZIP** no servidor

## 📸 Screenshots do Design

**Cores:**
- Fundo Primário: Azul Escuro (#1a2332)
- Destaque Verde: #2ecc71
- Destaque Laranja: #ff8c42
- Texto: Branco/Cinza Claro

**Efeitos:**
- Hover elevation em cards (+10px)
- Animações suaves (0.3s)
- Transições de gradiente
- Backdrop blur nos elementos

## 🤝 Contribuindo

Para adicionar novos componentes ou cores:
1. Manter consistência com a paleta de cores
2. Usar as variáveis CSS (`:root`)
3. Incluir animações suaves
4. Testar responsividade

## 📞 Suporte

Para dúvidas sobre personalização ou integração, revise:
- As variáveis CSS no início do arquivo
- Os comentários nas seções do CSS
- O arquivo HTML de exemplo

---

**Criado em**: 20 de março de 2026  
**Versão**: 1.0  
**Tema**: Doações - Azul/Verde/Laranja
