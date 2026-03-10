import cv2
import numpy as np
import matplotlib.pyplot as plt

def carregar_imagem(caminho: str) -> np.ndarray:
    img = cv2.imread(caminho)
    if img is None:
        raise ValueError(f"Erro ao carregar a imagem em '{caminho}'. Verifique o arquivo.")
    return img

def converter_para_cinza(img: np.ndarray) -> np.ndarray:
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

def plotar_histograma(img_cinza: np.ndarray) -> None:
    plt.figure(figsize=(8, 5))
    plt.hist(img_cinza.ravel(), bins=256, range=[0, 256], color='gray')
    plt.title('Histograma da Imagem em Escala de Cinza')
    plt.xlabel('Intensidade do Pixel')
    plt.ylabel('Frequência')
    plt.grid(alpha=0.3)

def aplicar_segmentacao_otsu(img_cinza: np.ndarray) -> np.ndarray:
    _, img_binarizada = cv2.threshold(img_cinza, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return img_binarizada

def melhorar_segmentacao_morfologica(img_binarizada: np.ndarray) -> np.ndarray:
    elemento_estruturante = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
    img_morfologica = cv2.morphologyEx(img_binarizada, cv2.MORPH_OPEN, elemento_estruturante, iterations=1)
    img_morfologica = cv2.morphologyEx(img_morfologica, cv2.MORPH_CLOSE, elemento_estruturante, iterations=1)
    return img_morfologica

def detectar_e_desenhar(img_original: np.ndarray, img_processada: np.ndarray, area_minima: float = 100) -> tuple[np.ndarray, int]:
    img_resultado = img_original.copy()
    contornos, _ = cv2.findContours(img_processada, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    objetos_validos = 0
    for contorno in contornos:
        area = cv2.contourArea(contorno)
        
        if area >= area_minima:
            objetos_validos += 1
            x, y, w, h = cv2.boundingRect(contorno)
            cv2.rectangle(img_resultado, (x, y), (x + w, y + h), (0, 255, 0), 2)
            
            texto = f"Area: {int(area)}"
            cv2.putText(img_resultado, texto, (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 255), 1)
            
    return img_resultado, objetos_validos

def pipeline_deteccao(caminho_imagem: str):
    img = carregar_imagem(caminho_imagem)
    img_cinza = converter_para_cinza(img)
    plotar_histograma(img_cinza)
    
    img_binarizada = aplicar_segmentacao_otsu(img_cinza)
    img_morfologica = melhorar_segmentacao_morfologica(img_binarizada)
    
    AREA_MINIMA_FILTRO = 500
    img_final, qtd_objetos = detectar_e_desenhar(img, img_morfologica, area_minima=AREA_MINIMA_FILTRO)
    
    cv2.putText(img_final, f"Objetos totais: {qtd_objetos}", (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)
    
    print(f"Total de objetos processados e contabilizados: {qtd_objetos}")
    
    h, w = img_final.shape[:2]
    if w > 1200 or h > 800:
        scala = min(1200/w, 800/h)
        img_exibicao = cv2.resize(img_final, None, fx=scala, fy=scala, interpolation=cv2.INTER_AREA)
    else:
        img_exibicao = img_final

    cv2.imshow("1. Imagem Cinza", img_cinza)
    cv2.imshow("2. Imagem Segmentada e Morfologia", img_morfologica)
    cv2.imshow(f"3. Resultado Final - Objetos Detectados: {qtd_objetos}", img_exibicao)
    
    plt.show() 
    
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    CAMINHO_FOTO = "img.jpg"
    try:
        pipeline_deteccao(CAMINHO_FOTO)
    except Exception as e:
        print(f"Erro na execução do pipeline: {e}")
