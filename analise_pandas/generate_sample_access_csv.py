"""Gera data/access_events_ficticio.csv nesta pasta (formato do export GET /v1/access-events/export.csv)."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "data" / "access_events_ficticio.csv"

ROWS = [
    (1, "TAG101", 1, "Ana Costa", "MAT101", 1, "entrada", "simulator", "Bem-vindo, Ana Costa.", "2026-05-08T07:30:00", "2026-05-08T07:30:00", 1),
    (2, "TAG102", 2, "Bruno Lima", "MAT102", 1, "entrada", "simulator", "Bem-vindo, Bruno Lima.", "2026-05-08T08:00:00", "2026-05-08T08:00:00", 1),
    (3, "TAG103", 3, "Carla Dias", "MAT103", 0, "acesso_negado", "simulator", "Colaborador sem permissao tentou acessar a sala: Carla Dias.", "2026-05-08T09:00:00", "2026-05-08T09:00:00", 1),
    (4, "TAG103", 3, "Carla Dias", "MAT103", 0, "acesso_negado", "simulator", "Colaborador sem permissao tentou acessar a sala: Carla Dias.", "2026-05-08T09:05:00", "2026-05-08T09:05:00", 1),
    (5, "TAG777", "", "Desconhecido", "", 0, "invasao", "raspberry-rfid", "Tag TAG777 desconhecida. Possivel tentativa de invasao.", "2026-05-08T10:00:00", "2026-05-08T10:00:00", 1),
    (6, "TAG101", 1, "Ana Costa", "MAT101", 1, "saida", "simulator", "Saida registrada para Ana Costa.", "2026-05-08T11:00:00", "2026-05-08T11:00:00", 1),
    (7, "TAG102", 2, "Bruno Lima", "MAT102", 1, "saida", "simulator", "Saida registrada para Bruno Lima.", "2026-05-08T11:45:00", "2026-05-08T11:45:00", 1),
    (8, "TAG101", 1, "Ana Costa", "MAT101", 1, "entrada", "simulator", "Bem-vindo de volta, Ana Costa.", "2026-05-08T13:00:00", "2026-05-08T13:00:00", 1),
    (9, "TAG101", 1, "Ana Costa", "MAT101", 1, "saida", "simulator", "Saida registrada para Ana Costa.", "2026-05-08T17:00:00", "2026-05-08T17:00:00", 1),
    (10, "TAG101", 1, "Ana Costa", "MAT101", 1, "entrada", "simulator", "Bem-vindo, Ana Costa.", "2026-05-09T08:00:00", "2026-05-09T08:00:00", 1),
    (11, "TAG101", 1, "Ana Costa", "MAT101", 1, "saida", "simulator", "Saida registrada para Ana Costa.", "2026-05-09T12:00:00", "2026-05-09T12:00:00", 1),
    (12, "TAG104", 4, "Diego Souza", "MAT104", 0, "acesso_negado", "simulator", "Colaborador sem permissao tentou acessar a sala: Diego Souza.", "2026-05-09T14:00:00", "2026-05-09T14:00:00", 1),
    (13, "TAG888", "", "Desconhecido", "", 0, "invasao", "raspberry-offline", "Tag TAG888 desconhecida. Possivel tentativa de invasao.", "2026-05-09T14:30:00", "2026-05-09T14:30:00", 1),
    (14, "TAG102", 2, "Bruno Lima", "MAT102", 1, "entrada", "simulator", "Bem-vindo, Bruno Lima.", "2026-05-09T15:00:00", "2026-05-09T15:00:00", 1),
    (15, "TAG102", 2, "Bruno Lima", "MAT102", 1, "saida", "simulator", "Saida registrada para Bruno Lima.", "2026-05-09T16:00:00", "2026-05-09T16:00:00", 1),
    (16, "TAG101", 1, "Ana Costa", "MAT101", 1, "entrada", "simulator", "Bem-vindo, Ana Costa.", "2026-05-10T08:00:00", "2026-05-10T08:00:00", 1),
    (17, "TAG102", 2, "Bruno Lima", "MAT102", 1, "entrada", "simulator", "Bem-vindo, Bruno Lima.", "2026-05-10T08:30:00", "2026-05-10T08:30:00", 1),
    (18, "TAG103", 3, "Carla Dias", "MAT103", 0, "acesso_negado", "simulator", "Colaborador sem permissao tentou acessar a sala: Carla Dias.", "2026-05-10T08:31:00", "2026-05-10T08:31:00", 1),
    (19, "TAG103", 3, "Carla Dias", "MAT103", 0, "acesso_negado", "simulator", "Colaborador sem permissao tentou acessar a sala: Carla Dias.", "2026-05-10T08:32:00", "2026-05-10T08:32:00", 1),
    (20, "TAG103", 3, "Carla Dias", "MAT103", 0, "acesso_negado", "simulator", "Colaborador sem permissao tentou acessar a sala: Carla Dias.", "2026-05-10T08:33:00", "2026-05-10T08:33:00", 1),
    (21, "TAG104", 4, "Diego Souza", "MAT104", 0, "acesso_negado", "simulator", "Colaborador sem permissao tentou acessar a sala: Diego Souza.", "2026-05-10T08:40:00", "2026-05-10T08:40:00", 1),
    (22, "TAG103", 3, "Carla Dias", "MAT103", 0, "acesso_negado", "simulator", "Colaborador sem permissao tentou acessar a sala: Carla Dias.", "2026-05-10T08:45:00", "2026-05-10T08:45:00", 1),
    (23, "TAG104", 4, "Diego Souza", "MAT104", 0, "acesso_negado", "simulator", "Colaborador sem permissao tentou acessar a sala: Diego Souza.", "2026-05-10T08:46:00", "2026-05-10T08:46:00", 1),
    (24, "TAG777", "", "Desconhecido", "", 0, "invasao", "raspberry-rfid", "Tag TAG777 desconhecida. Possivel tentativa de invasao.", "2026-05-10T09:00:00", "2026-05-10T09:00:00", 1),
    (25, "TAG999", "", "Desconhecido", "", 0, "invasao", "simulator", "Tag TAG999 desconhecida. Possivel tentativa de invasao.", "2026-05-10T09:15:00", "2026-05-10T09:15:00", 1),
    (26, "TAG101", 1, "Ana Costa", "MAT101", 1, "saida", "simulator", "Saida registrada para Ana Costa.", "2026-05-10T12:00:00", "2026-05-10T12:00:00", 1),
    (27, "TAG102", 2, "Bruno Lima", "MAT102", 1, "saida", "simulator", "Saida registrada para Bruno Lima.", "2026-05-10T12:30:00", "2026-05-10T12:30:00", 1),
    (28, "TAG103", 3, "Carla Dias", "MAT103", 0, "acesso_negado", "simulator", "Colaborador sem permissao tentou acessar a sala: Carla Dias.", "2026-05-10T13:00:00", "2026-05-10T13:00:00", 1),
    (29, "TAG103", 3, "Carla Dias", "MAT103", 0, "acesso_negado", "simulator", "Colaborador sem permissao tentou acessar a sala: Carla Dias.", "2026-05-10T13:05:00", "2026-05-10T13:05:00", 1),
    (30, "TAG101", 1, "Ana Costa", "MAT101", 1, "entrada", "simulator", "Bem-vindo de volta, Ana Costa.", "2026-05-10T14:00:00", "2026-05-10T14:00:00", 1),
    (31, "TAG102", 2, "Bruno Lima", "MAT102", 1, "entrada", "simulator", "Bem-vindo de volta, Bruno Lima.", "2026-05-10T14:15:00", "2026-05-10T14:15:00", 1),
    (32, "TAG777", "", "Desconhecido", "", 0, "invasao", "raspberry-rfid", "Tag TAG777 desconhecida. Possivel tentativa de invasao.", "2026-05-10T15:00:00", "2026-05-10T15:00:00", 1),
    (33, "TAG101", 1, "Ana Costa", "MAT101", 1, "saida", "simulator", "Saida registrada para Ana Costa.", "2026-05-10T18:00:00", "2026-05-10T18:00:00", 1),
    (34, "TAG102", 2, "Bruno Lima", "MAT102", 1, "saida", "simulator", "Saida registrada para Bruno Lima.", "2026-05-10T18:10:00", "2026-05-10T18:10:00", 1),
    (35, "TAG103", 3, "Carla Dias", "MAT103", 0, "acesso_negado", "simulator", "Colaborador sem permissao tentou acessar a sala: Carla Dias.", "2026-05-10T17:00:00", "2026-05-10T17:00:00", 1),
    (36, "TAGAAA", "", "Desconhecido", "", 0, "invasao", "simulator", "Tag TAGAAA desconhecida. Possivel tentativa de invasao.", "2026-05-10T18:30:00", "2026-05-10T18:30:00", 1),
]

FIELDNAMES = [
    "id",
    "tag_id",
    "collaborator_id",
    "collaborator_name",
    "registration",
    "authorized",
    "event_type",
    "origin",
    "message",
    "read_at",
    "created_at",
    "synced",
]


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(FIELDNAMES)
        for row in ROWS:
            w.writerow(row)
    print(f"Escrito {len(ROWS)} linhas em {OUT}")


if __name__ == "__main__":
    main()
