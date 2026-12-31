"""Genera las imágenes de assets/ y el icono del plugin a partir de assets/logo.webp y el texto real de las skills.
Uso: python3 scripts/generar-imagenes.py   (requiere Pillow, numpy y la fuente JetBrains Mono)"""
import glob, os, random, re
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
FUENTE = os.environ.get("JETBRAINS_MONO", "/usr/share/fonts/truetype/jetbrains-mono") + "/JetBrainsMono-%s.ttf"
FONDO, CREMA, GRIS = (10, 10, 9), (237, 230, 214), (150, 143, 131)
NOMBRE = "Hypatia"
LEMA = ("Lo que falta, se marca.", "Lo que se afirma, se prueba.")
CUADROS, MS = 84, 120           # bucle de 10 s

def letra(peso, cuerpo): return ImageFont.truetype(FUENTE % peso, cuerpo)
def texto(ruta):
    crudo = " ".join(re.sub(r"^---.*?---", "", open(f, encoding="utf8").read(), flags=re.S) for f in sorted(glob.glob(ruta)))
    return re.sub(r"\s+", " ", re.sub(r"[-|]{3,}", " ", crudo)).strip()

def degradado(t):
    """Verde hoja a rosa fucsia en OKLab, con los mismos valores del logo. t: matriz de 0 a 1."""
    t = np.clip(t, 0, 1); t = t*t*(3-2*t)
    L, a, b = .88-.11*t, -.124+.299*t, .117-.152*t + .07*t*(1-t)
    l, m, s = ((L + x*a + y*b)**3 for x, y in ((.3963377774, .2158037573), (-.1055613458, -.0638541728), (-.0894841775, -1.291485548)))
    rgb = np.stack([4.0767416621*l-3.3077115913*m+.2309699292*s, -1.2684380046*l+2.6097574011*m-.3413193965*s, -.0041960863*l-.7034186147*m+1.707614701*s], -1)
    return 255*np.clip(np.where(rgb < .0031308, 12.92*rgb, 1.055*np.maximum(rgb, 0)**(1/2.4)-.055), 0, 1)

def malla(w, h, cuerpo, crudo, peso="Medium", salto=0, espacio=" "):
    """Cobertura (0 a 1) del texto en una grilla fija, y el tamaño de celda."""
    im = Image.new("L", (w, h)); d = ImageDraw.Draw(im); f = letra(peso, cuerpo)
    cw, lh = f.getlength("0"), round(cuerpo*1.24); n = int(w/cw)+1
    for r in range(h//lh + 1):
        i = (salto + r*n) % (len(crudo)-n)
        d.text((0, r*lh), crudo[i:i+n].replace(" ", espacio), font=f, fill=255, features=["-liga", "-calt"])
    return np.asarray(im, float)/255, cw, lh

def lienzo(w, h, alto, cx, cy, tx, cuerpos, semilla=5):
    """Prepara la portada y devuelve cuadro(t), con t de 0 a 1. cuadro(0) y cuadro(1) son iguales."""
    rng = random.Random(semilla)
    logo = np.asarray(Image.open("assets/logo.webp").convert("RGBA").resize((alto, alto), Image.LANCZOS), float)
    P, A = np.zeros((h, w, 3)), np.zeros((h, w))
    x0, y0 = cx-alto//2, cy-alto//2
    ys, xs = slice(max(0, y0), min(h, y0+alto)), slice(max(0, x0), min(w, x0+alto))
    trozo = logo[ys.start-y0:ys.stop-y0, xs.start-x0:xs.stop-x0]
    A[ys, xs] = trozo[..., 3]/255; P[ys, xs] = trozo[..., :3]*A[ys, xs][..., None]
    # el rostro y el cuello quedan en negro: sin texto de fondo entre los bordes de la silueta
    dentro = np.zeros((h, w))
    for y in range(h):
        c = np.flatnonzero((A[max(0, y-20):y+21] > .3).any(0))
        if len(c): dentro[y, c[0]:c[-1]] = 1
    libre = 1 - np.asarray(Image.fromarray(np.uint8(dentro*255)).filter(ImageFilter.GaussianBlur(5)), float)/255
    crudo = texto("skills/*/SKILL.md")
    M, cw, lh = malla(w, h, 15, crudo)
    M *= libre
    Y, X = np.mgrid[0:h, 0:w]
    col, fil = (X/cw).astype(int), Y//lh
    ncol, nfil = col.max()+1, fil.max()+1
    tinte = degradado(((X-x0)*.75 + Y*alto/h*.65)/alto/.44 - .50/.44)
    # textos fijos
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); c1, c2 = cuerpos
    ty = h//2 - int(c1*.98)
    d.text((tx-c1*.06, ty), NOMBRE, font=letra("ExtraBold", c1), fill=CREMA)
    d.text((tx, ty+c1*1.42), LEMA[0], font=letra("Bold", c2), fill=CREMA)
    d.text((tx, ty+c1*1.42+c2*1.5), LEMA[1], font=letra("Italic", c2), fill=GRIS)
    R = np.asarray(im, float); ra = R[..., 3:]/255
    caja = im.getbbox(); hueco = Image.new("L", (w, h), 0)
    ImageDraw.Draw(hueco).rectangle((caja[0]-30, caja[1]-24, caja[2]+30, caja[3]+24), fill=255)
    M *= 1 - .9*np.asarray(hueco.filter(ImageFilter.GaussianBlur(28)), float)/255
    # gotas: (columna, fase, largo de la estela, fuerza); cada una da una vuelta por bucle
    gotas = [(c, rng.random(), rng.uniform(2, 5), rng.uniform(.4, .8)) for c in rng.sample(range(ncol), ncol//5)]
    # destellos: letras sueltas que se encienden 1,4 s, cada una a su tiempo y en 7 lugares distintos por bucle
    destellos = [(rng.random(), [(rng.randrange(nfil), rng.randrange(ncol)) for _ in range(7)]) for _ in range(40)]
    fase = np.array([rng.random() for _ in range(w//4+1)])[X//4]
    def cuadro(t):
        luz = np.zeros((nfil, ncol)); k = np.arange(nfil)
        for c, f, largo, fz in gotas:
            cabeza = ((f + t) % 1)*(nfil+14) - 7
            atras = cabeza - k
            luz[:, c] = np.maximum(luz[:, c], fz*np.where(atras >= 0, np.exp(-atras/largo), np.exp(atras*2.5)))
        for f, lugares in destellos:
            q = (7*t + f) % 7; y, x = lugares[int(q)]
            luz[y, x] = max(luz[y, x], .6*np.sin(np.pi*(q % 1)))
        G = luz[fil, col][..., None]
        F = np.array(FONDO)*np.ones((h, w, 1)) + M[..., None]*(24*(1-G) + tinte*G*.8)
        # pulso que baja por la silueta, con un desfase leve por columna
        onda = np.cos(np.pi*(Y/h*1.0 - 2*t/2 + fase*.10))**2
        F = F*(1-A[..., None]*.6) + P*(1.12 + .3*onda**6)[..., None]
        F = F*(1-ra) + R[..., :3]*ra
        return Image.fromarray(np.uint8(np.clip(F, 0, 255)))
    return cuadro

def silueta_de_texto(w, h, dibujo, crudo, cuerpo, tono, salto=0):
    """Una forma rellena con texto encendido sobre texto apagado."""
    ma = Image.new("L", (w, h)); dibujo(ImageDraw.Draw(ma), w, h)
    m = np.asarray(ma, float)[..., None]/255
    fino, *_ = malla(w, h, cuerpo, crudo, "Medium", salto); grueso, *_ = malla(w, h, cuerpo, crudo, "ExtraBold", salto, "·")
    halo = np.asarray(ma.filter(ImageFilter.GaussianBlur(h/14)), float)[..., None]/255
    X = np.mgrid[0:h, 0:w][1]/w
    c = degradado(tono(X))
    F = np.array(FONDO) + 26*fino[..., None]*(1-m) + c*halo*.16*(1-m) + m*(c*.5*(1-grueso[..., None]) + (c*.6+102)*grueso[..., None])
    return Image.fromarray(np.uint8(np.clip(F, 0, 255)))

if __name__ == "__main__":
    webp = dict(quality=78, method=6)
    cuadro = lienzo(1600, 640, 720, 1200, 322, 110, (128, 34))
    cuadros = [cuadro(i/CUADROS) for i in range(CUADROS)]
    assert not np.abs(np.asarray(cuadro(1), int) - np.asarray(cuadros[0], int)).any(), "el bucle no cierra"
    cuadros[0].save("assets/banner.webp", save_all=True, append_images=cuadros[1:], duration=MS, loop=0, quality=62, method=4)
    cuadros[0].save("assets/banner-fija.webp", quality=88, method=6)
    lienzo(1280, 640, 700, 960, 322, 70, (104, 27))(0).save("assets/social-preview.png", optimize=True)

    logo = Image.open("assets/logo.webp").convert("RGBA").resize((1024, 1024), Image.LANCZOS)
    Image.alpha_composite(Image.new("RGBA", logo.size, FONDO+(255,)), logo).convert("RGB").save(".claude-plugin/icon.png", optimize=True)

    skills = ["roles", "resumir", "critica", "acta", "requisitos", "comparar", "decidir", "verificar"]
    assert sorted(skills) == sorted(os.listdir("skills")), "falta una skill en la lista"
    for i, s in enumerate(skills):
        f = letra("ExtraBold", 112)
        silueta_de_texto(720, 200, lambda d, w, h: d.text((w/2, h/2), s, font=f, fill=255, anchor="mm"),
                         texto(f"skills/{s}/SKILL.md"), 13, lambda X: (i + X)/len(skills)).save(f"assets/skill-{s}.webp", **webp)

    # divisor: una rama de laurel cuyas hojas son paréntesis
    w, h = 1600, 48; im = Image.new("L", (w, h)); f = letra("Medium", 24)
    hoja = Image.new("L", (40, 40)); d = ImageDraw.Draw(hoja)
    d.text((15, 20), "(", font=f, fill=255, anchor="mm"); d.text((24, 20), ")", font=f, fill=255, anchor="mm")
    ImageDraw.Draw(im).line((0, h//2, w, h//2), fill=110)
    for k, x in enumerate(range(20, w-20, 26)):
        q = hoja.rotate(-55 if k % 2 else -125, Image.BICUBIC); im.paste(255, (x-20, h//2-20 + (-9 if k % 2 else 9)), q)
    X = np.mgrid[0:h, 0:w][1]/w
    a = np.asarray(im, float)*np.sin(np.pi*X)*.8
    Image.fromarray(np.uint8(np.dstack([degradado(X)*.85, a]))).save("assets/divisor.webp", **webp)
