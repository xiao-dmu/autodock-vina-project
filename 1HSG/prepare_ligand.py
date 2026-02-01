from rdkit import Chem
from rdkit.Chem import AllChem
from meeko import MoleculePreparation
from meeko import PDBQTWriterLegacy  # 关键修复：引入专门的写入器

# 1. 设置输入输出文件名
input_sdf = "ligand.sdf"
output_pdbqt = "ligand.pdbqt"

# 使用 RDKit 读取分子
suppl = Chem.SDMolSupplier(input_sdf, removeHs=False)
mol = suppl[0]

if mol is None:
    print(f"Error: Could not read {input_sdf}")
else:
    print("1. 分子读取成功")

    # 2. 加氢 (Add Hydrogens) - 解决 implicit Hs 报错
    mol_with_h = Chem.AddHs(mol, addCoords=True)
    print("2. 氢原子已添加")

    # 3. 生成 3D 构象
    AllChem.EmbedMolecule(mol_with_h, randomSeed=42)
    print("3. 3D 构象已生成")

    # 4. 使用 Meeko 准备分子
    preparator = MoleculePreparation()
    mol_setups = preparator.prepare(mol_with_h)
    
    # 5. 写入 PDBQT 文件 (修复部分)
    # 新版 Meeko 中，prepare 返回的是 Setup 对象列表
    # 需要用 PDBQTWriterLegacy 将 Setup 对象转换为字符串
    setup = mol_setups[0]
    pdbqt_string, is_ok, error_msg = PDBQTWriterLegacy.write_string(setup)

    if is_ok:
        with open(output_pdbqt, "w") as f:
            f.write(pdbqt_string)
        print(f"4. 转换完成！输出文件: {output_pdbqt}")
    else:
        print(f"Error generating PDBQT: {error_msg}")