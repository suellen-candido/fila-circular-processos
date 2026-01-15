class Processo:
    def __init__(self, nome, tempo_total):
        self.nome = nome
        self.tempo_restante = tempo_total

    def __str__(self):
        return f"{self.nome}({self.tempo_restante})"

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinked:
    def __init__(self):
        self._head = None
        self._length = 0

    def insert_at_end(self, data):
        new_node = Node(data)
        if self._head is None:
            self._head = new_node
            new_node.next = self._head
        else:
            current = self._head
            while current.next != self._head:
                current = current.next
            current.next = new_node
            new_node.next = self._head
        self._length += 1

    def display(self):
        if self._head is None:
            print("Lista vazia!")
            return
        print('-=' * 30)
        print('- Nº Elementos', self._length)
        current = self._head
        count = 0
        while count < 10:
            print(current.data, end=' --> ')
            current = current.next
            count += 1

    def adicionar_processo(self, nome, tempo):
        proc = Processo(nome, tempo)
        self.insert_at_end(proc)

    def _remover_head(self):
        if self._head is None:
            return
        if self._head.next == self._head:
            self._head = None
        else:
            current = self._head
            while current.next != self._head:
                current = current.next
            current.next = self._head.next
            self._head = self._head.next
        self._length -= 1

    def simular_processos(self, unidades=5):
        while self._length > 0:
            proc = self._head.data

            print(f"Executando {proc.nome} por {unidades}s")
            proc.tempo_restante -= unidades
            print(f"Resto: {proc.tempo_restante}s")

            self._head = self._head.next

            if proc.tempo_restante <= 0:
                print(f"- {proc.nome} foi excluído.")
                current = self._head
                while current.next.data != proc:
                    current = current.next
                if current.next == current.next.next:  # único nó
                    self._head = None
                else:
                    current.next = current.next.next
                self._length -= 1
            self.display()

        print("-="*30)
        print("- Fim, obrigada por testar -!")

fila = CircularLinked()
fila.adicionar_processo("P1", 15)
fila.adicionar_processo("P2", 20)
fila.adicionar_processo("P3", 5)
fila.simular_processos(unidades=5)
