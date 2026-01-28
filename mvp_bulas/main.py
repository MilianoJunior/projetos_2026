from controllers.inventario_controller import InventarioController
from controllers.extrator_controller import ExtratorController

def main():
    # print("--- ETAPA 2: Inventário ---")
    # controller_inv = InventarioController(assets_dir="assets")
    # controller_inv.processar_pdfs()
    
    print("\n--- ETAPA 3: Extração e Segmentação ---")
    controller_ext = ExtratorController(assets_dir="assets")
    controller_ext.processar_pdfs()
    
    print("Processo finalizado.")

if __name__ == "__main__":
    main()
