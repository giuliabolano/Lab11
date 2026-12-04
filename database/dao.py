from database.DB_connect import DBConnect
from model.model import Stazione, Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    #interroga il database per prelevare le stazioni o le tratte dalle tabelle "stazione" e "tratta"
    @staticmethod
    def get_all_stazioni() -> dict[int, Stazione]:
        cnx = DBConnect.get_connection()
        result = {}
        if cnx is None:
            print("Errore di connessione al database")
            return result

        cursor = cnx.cursor(dictionary=True)
        query = """SELECT * FROM stazione"""
        cursor.execute(query)

        for row in cursor:
            stazione = Stazione(
                id=row["id"],
                nome=row["nome"],
                localita=row["localita"],
                altitudine=row["altitudine"],
                binari=row["binari"],
                attiva=row["attiva"]
            )
            result[stazione.id] = stazione

        cursor.close()
        cnx.close()
        return result

    @staticmethod
    def get_tratte_fino_ad_anno(year: int) -> list[Tratta]:
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Errore di connessione al database")
            return result

        cursor = cnx.cursor(dictionary=True)
        query = """SELECT * FROM tratta WHERE anno <= %s"""
        cursor.execute(query, (year,))

        for row in cursor:
            tratta = Tratta(
                id=row["id"],
                id_stazione1=row["id_stazione1"],
                id_stazione2=row["id_stazione2"],
                distanza=row["distanza"],
                tipo=row["tipo"],
                durata=row["durata"],
                anno=row["anno"]
            )
            result.append(tratta)

        cursor.close()
        cnx.close()
        return result


