
# ================================================================
# 1. FACTORY PATTERN – Criação de Ferramentas
# ================================================================

class Ferramenta:
    def usar(self):
        pass

class Pincel(Ferramenta):
    def usar(self):
        print("Usando o Pincel para pintar...")

class Caneta(Ferramenta):
    def usar(self):
        print("Usando a Caneta para desenhar linhas finas...")

class Borracha(Ferramenta):
    def usar(self):
        print("Usando a Borracha para apagar o desenho...")

class FerramentaFactory:
    @staticmethod
    def criar_ferramenta(tipo):
        if tipo == "pincel":
            return Pincel()
        elif tipo == "caneta":
            return Caneta()
        elif tipo == "borracha":
            return Borracha()
        else:
            raise ValueError("Ferramenta desconhecida!")

# ================================================================
# 2. MEMENTO PATTERN – Sistema de histórico (Ctrl+Z)
# ================================================================

class Memento:
    def __init__(self, estado):
        self.estado = estado

class Editor:
    def __init__(self):
        self.estado = "vazio"

    def definir_estado(self, estado):
        print(f"Estado atual alterado para: {estado}")
        self.estado = estado

    def salvar(self):
        print("Estado salvo no histórico.")
        return Memento(self.estado)

    def restaurar(self, memento):
        print("Estado restaurado!")
        self.estado = memento.estado
        print("Estado atual:", self.estado)

# ================================================================
# 3. SINGLETON PATTERN – Configurações Globais
# ================================================================

class Configuracoes:
    _instancia = None

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super(Configuracoes, cls).__new__(cls)
            cls._instancia.tema = "claro"
            cls._instancia.idioma = "pt-BR"
            cls._instancia.tamanho_tela = "1920x1080"
        return cls._instancia

    def mostrar(self):
        print(f"Tema: {self.tema}, Idioma: {self.idioma}, Tela: {self.tamanho_tela}")

# ================================================================
# 4. OBSERVER PATTERN – Sistema de Alertas
# ================================================================

class Observador:
    def atualizar(self, mensagem):
        pass

class PainelMensagens(Observador):
    def atualizar(self, mensagem):
        print(f"[Painel] {mensagem}")

class SistemaEventos:
    def __init__(self):
        self.observadores = []

    def registrar(self, obs):
        self.observadores.append(obs)

    def notificar(self, mensagem):
        for obs in self.observadores:
            obs.atualizar(mensagem)

# ================================================================
# 5. ADAPTER PATTERN – Integração com Sistema Antigo
# ================================================================

class FerramentaAntiga:
    def desenhar_linha(self):
        print("Desenhando linha no sistema antigo...")

class FerramentaAntigaAdapter(Ferramenta):
    def __init__(self, ferramenta_antiga):
        self.ferramenta_antiga = ferramenta_antiga

    def usar(self):
        print("Adaptando ferramenta antiga para o novo sistema:")
        self.ferramenta_antiga.desenhar_linha()

# ================================================================
# SISTEMA PRINCIPAL – Demonstração
# ================================================================

if __name__ == "__main__":
    eventos = SistemaEventos()
    painel = PainelMensagens()
    eventos.registrar(painel)

    print("\n--- FACTORY ---")
    ferramenta = FerramentaFactory.criar_ferramenta("pincel")
    ferramenta.usar()
    eventos.notificar("Ferramenta alterada para Pincel")

    print("\n--- SINGLETON ---")
    config = Configuracoes()
    config.tema = "escuro"
    config.mostrar()
    eventos.notificar("Configurações modificadas")

    print("\n--- MEMENTO (Salvar e Restaurar) ---")
    editor = Editor()
    editor.definir_estado("Desenho inicial")
    backup = editor.salvar()
    eventos.notificar("Estado salvo no histórico")

    editor.definir_estado("Desenho modificado")
    eventos.notificar("Estado modificado")

    editor.restaurar(backup)
    eventos.notificar("Estado restaurado")

    print("\n--- ADAPTER (Ferramenta antiga) ---")
    ferramenta_velha = FerramentaAntigaAdapter(FerramentaAntiga())
    ferramenta_velha.usar()
    eventos.notificar("Ferramenta antiga usada via Adaptador")
