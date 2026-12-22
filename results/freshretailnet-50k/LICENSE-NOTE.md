# Licence and credit

The files in `recovery/`, `recovered-demand/` and `forecasts/` are derived from **FreshRetailNet-50K**, a dataset published by Dingdong under the Creative Commons Attribution 4.0 International licence (CC BY 4.0): https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K

They are released under the same licence, CC BY 4.0. Credit for the underlying data goes to Dingdong. If you use these files, cite the dataset's paper:

> Yangyang Wang, Jiawei Gu, Li Long, Xin Li, Li Shen, Zhouyu Fu, Xiangjun Zhou, Xu Jiang. *FreshRetailNet-50K: A Stockout-Annotated Censored Demand Dataset for Latent Demand Recovery and Forecasting in Fresh Retail.* arXiv:2505.16319, 2025.

What was changed from the dataset: these files hold values computed from it (recovered demand and forecasts), keyed by the dataset's own `store_id`, `product_id` and date. They do not hold the dataset's other columns.

The files in `tft-score-tables/` and the files named `timesnet-rerun*` and `dlinear_*` are outputs of the dataset authors' baseline code, https://github.com/Dingdong-Inc/frn-50k-baseline (Apache License 2.0), run by us at commit `8af694a0`. `chronos-2_*` files are forecasts of Amazon's Chronos-2 model (Apache License 2.0), run by us.

`score.py` imports the baseline code from a clone and copies none of it.
