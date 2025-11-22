import argparse
import json
import os
from datetime import datetime

DATA_FILE = os.path.join(os.path.dirname(__file__), "data.json")


def load_data():
	if not os.path.exists(DATA_FILE):
		return []
	try:
		with open(DATA_FILE, "r", encoding="utf-8") as f:
			return json.load(f)
	except Exception:
		return []


def save_data(animes):
	with open(DATA_FILE, "w", encoding="utf-8") as f:
		json.dump(animes, f, ensure_ascii=False, indent=2)


def add_anime(title):
	animes = load_data()
	# evitar duplicatas (case-insensitive)
	normalized = [a.get("title","") .strip().lower() for a in animes]
	if title.strip().lower() in normalized:
		print(f"'{title}' já está na lista.")
		return
	entry = {"title": title.strip(), "added_at": datetime.utcnow().isoformat() + "Z"}
	animes.append(entry)
	save_data(animes)
	print(f"Adicionado: {title}")


def list_animes():
	animes = load_data()
	if not animes:
		print("Nenhum anime registrado.")
		return
	for i, a in enumerate(animes, start=1):
		title = a.get("title", "<sem título>")
		added = a.get("added_at", "?")
		print(f"{i}. {title} (adicionado: {added})")


def make_parser():
	parser = argparse.ArgumentParser(description="animeCount — registre e veja animes assistidos")
	sub = parser.add_subparsers(dest="command")

	p_add = sub.add_parser("add", help="Adicionar um anime à lista")
	p_add.add_argument("title", nargs="+", help="Título do anime")

	p_list = sub.add_parser("list", help="Listar animes registrados")

	return parser


def main(argv=None):
	parser = make_parser()
	args = parser.parse_args(argv)
	if args.command == "add":
		title = " ".join(args.title)
		add_anime(title)
	elif args.command == "list":
		list_animes()
	else:
		parser.print_help()


if __name__ == "__main__":
	main()