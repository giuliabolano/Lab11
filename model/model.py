import networkx as nx
from collections import deque

class Stazione:
    def __init__(self, id, nome, localita, altitudine, binari, attiva):
        self.id = id
        self.nome = nome
        self.localita = localita
        self.altitudine = altitudine
        self.binari = binari
        self.attiva = attiva

    def __hash__(self):
        return hash(self.id)

    def __eq__(self, other):
        return isinstance(other, Stazione) and self.id == other.id

    def __str__(self):
        return f"[{self.id}] {self.nome} ({self.localita})"

class Tratta:
    def __init__(self, id, id_stazione1, id_stazione2, distanza, tipo, durata, anno):
        self.id = id
        self.id_stazione1 = id_stazione1
        self.id_stazione2 = id_stazione2
        self.distanza = distanza
        self.tipo = tipo
        self.durata = durata
        self.anno = anno

    def __str__(self):
        return f"Tratta {self.id}"


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._id_map_stazioni = {}

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # costruisce grafo non orientato e non pesato fino all'anno indicato
        from database.dao import DAO

        self.G.clear()  # Pulisce il grafo da eventuali esecuzioni precedenti

        # 1. Recupero tutte le stazioni nella mappa {id: Stazione}
        self._id_map_stazioni = DAO.get_all_stazioni()

        # 2. Recupero solo le tratte attive fino all'anno selezionato
        tratte = DAO.get_tratte_fino_ad_anno(year)

        # 3. Aggiungo gli archi: NetworkX aggiunge automaticamente i nodi
        #    coinvolti in ogni arco, escludendo così le stazioni isolate!
        for t in tratte:
            u = self._id_map_stazioni.get(t.id_stazione1)
            v = self._id_map_stazioni.get(t.id_stazione2)
            if u is not None and v is not None:
                self.G.add_edge(u, v)


    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # restituisce il grafo (numero di vicini diretti) del nodo stazione
        return self.G.degree(node)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        #esegue le tecniche di ricerca e restituisce l'elenco delle stazioni raggiungibili escludendo il nodo di partenza
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        c = self.get_reachable_recursive(start)

        # Verifica rapida in console che i metodi diano lo stesso risultato
        print(f"BFS NetworkX: {len(a)} | Iterativo: {len(b)} | Ricorsivo: {len(c)}")
        return b

        # --- TECNICA 1: Metodi integrati di NetworkX (BFS / DFS Tree) ---
    def get_reachable_bfs_tree(self, start):
        tree = nx.bfs_tree(self.G, start)
        nodes = list(tree.nodes())
        nodes.remove(start)  # Rimuovo il nodo di partenza come richiesto
        return nodes

        # --- TECNICA 2: Algoritmo iterativo con deque ---
    def get_reachable_iterative(self, start):
        visitati = []
        da_visitare = deque([start])

        while da_visitare:
            nodo_corrente = da_visitare.popleft()  # Estrae il primo elemento (FIFO - BFS)
            if nodo_corrente not in visitati:
                visitati.append(nodo_corrente)
                for vicino in self.G.neighbors(nodo_corrente):
                    if vicino not in visitati:
                        da_visitare.append(vicino)

        visitati.remove(start)  # Rimuovo il nodo di partenza
        return visitati

        # --- TECNICA 3: Algoritmo ricorsivo DFS ---
    def get_reachable_recursive(self, start):
        visitati = []
        self._ricorsione(start, visitati)
        visitati.remove(start)  # Rimuovo il nodo di partenza
        return visitati

    def _ricorsione(self, nodo_corrente, visitati):
        visitati.append(nodo_corrente)
        for vicino in self.G.neighbors(nodo_corrente):
            if vicino not in visitati:
                self._ricorsione(vicino, visitati)
