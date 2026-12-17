"""CLI Python penghitung pencapaian target penjualan: persen, sisa target, dan kebutuhan per hari."""
import argparse
def pencapaian(target,tercapai,sisa_hari):
    persen=tercapai/target*100 if target else 0
    sisa=max(0,target-tercapai)
    per_hari=sisa/sisa_hari if sisa_hari>0 else sisa
    return persen,sisa,per_hari
def main():
    p=argparse.ArgumentParser(description="Hitung pencapaian target"); p.add_argument("target",type=float); p.add_argument("tercapai",type=float); p.add_argument("sisa_hari",type=int); a=p.parse_args()
    persen,sisa,per_hari=pencapaian(a.target,a.tercapai,a.sisa_hari)
    print(f"Pencapaian: {persen:.1f}%\nSisa target: Rp{sisa:,.0f}\nPerlu per hari: Rp{per_hari:,.0f}")
if __name__=="__main__": main()
