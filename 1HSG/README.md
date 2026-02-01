
### 总体概述
为了进行分子对接，我们需要准备配体文件，受体文件，然后使用 autodeck-vina 运行分子对接命令

### 

### 配体文件准备
我们使用 mekoo 进行配体文件从 sdf 到 pdbqt 格式的转换（这是因为 mekoo 库需要 sdf 格式的文件作为输入）

1. 从 [pubchem](https://pubchem.ncbi.nlm.nih.gov/) 下载需要的配体文件，重命名为`ligand.sdf`。
2. 运行 `python prepare_ligand.py` 命令，给下载的配体文件加氢，得到输出文件 `ligand.pdbqt`。


### 受体文件准备
我们首先下载原始 1HSG 受体，命名为`1HSG.pdb`，然后使用 pymol 进行去水加氢，然后使用 mekoo 进行受体文件从 pdb 到 pdbqt 格式的转换（这是因为 mekoo 库需要 pdb 格式的文件作为输入）。

1. 从[PDB](https://www.rcsb.org/) 下载需要的受体文件，直接是 pdb 格式，命名为`1HSG.pdb`。
2. 在 pymol 中完成脱水，加氢，获取中心点，保存 receptor_clean.pdb文件。具体命令如下所示。

```shell
# 删除水分子 
remove solvent 

# 选择原始配体的位置
select ligand, resn MK1

# 保存 原始文件中的 原始受体文件
save ligand_original.pdb, ligand

# 显示为球形
show spheres, ligand

# 获取中心坐标（看输出 取max min 平均值）
get_extent ligand

手动创建 config.txt 文件，将相关属性写入

# 删除原来的配体 
remove resn MK1

# 删除其他杂质 
remove inorganic 

# 添加氢原子 
h_add

# 保存清理后的蛋白质 
save receptor_clean.pdb
```

3. 运行如下命令，得到 prepare.pdbqt文件。
```shell
mk_prepare_receptor.py -i receptor_clean.pdb -o prepare -p
```

4. 使用 vina 进行分子对接，运行如下命令进行。`vina --config config.txt --out result.pdbqt`

5. 按照如下命令在 pymol 中进行可视化。


```shell
#打开 PyMOL
#加载蛋白质：
load prepare.pdbqt
#加载对接结果：
load result.pdbqt
#美化显示：
# 蛋白质显示为卡通 
show cartoon, prepare 
color cyan, prepare
# 配体显示为棍状 
show sticks, result 
color yellow, result
# 只显示 mode 1（最佳结果）
# 1. 先确保配体是显示的
enable result
# 2. 将 result 对象锁定在第 1 个状态 (state 1)
set state, 1, result
#进阶美化：
#显示氢键
distance hbonds, prepare, result, mode=2
#显示活性位点残基
select active_site, prepare within 5 of result
show sticks, active_site 
color green, active_site
#对比原始结构
#验证对接是否成功：
# 加载原始配体
load ligand_original.pdb
#对比
show sticks, ligand_original 
color magenta, ligand_original
#计算 RMSD
align ligand_original, result
```