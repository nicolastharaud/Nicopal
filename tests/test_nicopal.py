# =================================================== #
# The following code was developed using ChatGPT.5-2  #
# All suggestions were verified by a human            #
# Created on : 16/12/2026                             #
# =================================================== #

import numpy as np
import builtins
import importlib.util
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import pytest
import nicopal as ncp


@pytest.fixture(autouse=True)
def close_figures():
    yield
    plt.close("all")

# -------------------- #
def test_version():
    assert isinstance(ncp.version, str)
    assert "Nicopal" in ncp.version
    assert "1.0.1" in ncp.version

# -------------------- #
def test_pal_returns_colormap():
    cmap = ncp.pal("arsenic")
    assert isinstance(cmap, mcolors.LinearSegmentedColormap)

# -------------------- #
def test_pal_custom_number_of_colors():
    cmap = ncp.pal("arsenic", N=32)
    assert cmap.N == 32

# -------------------- #
def test_pal_reverse():
    normal = ncp.pal("arsenic")
    reversed_cmap = ncp.pal("arsenic", reverse=True)
    values = np.linspace(0, 1, 20)
    for value in values:
        assert reversed_cmap(value) == pytest.approx(normal(1 - value), abs=0.01)

# -------------------- #
def test_pal_divergent_center():
    cmap = ncp.pal("cobalt", center="dark")
    assert isinstance(cmap, mcolors.LinearSegmentedColormap)

# -------------------- #
def test_pal_invalid_center():
    with pytest.raises(ValueError):
        ncp.pal("cobalt", center="invalid")

# -------------------- #
def test_pal_center_on_non_divergent_palette():
    with pytest.raises(ValueError):
        ncp.pal("arsenic", center="dark")

# -------------------- #
def test_pal_hex_returns_list():
    colors = ncp.pal_hex("arsenic")
    assert isinstance(colors, list)
    assert len(colors) > 0
    assert all(isinstance(color, str) for color in colors)

# -------------------- #
def test_pal_hex_custom_number_of_colors():
    colors = ncp.pal_hex("arsenic", N=10)
    assert len(colors) == 10
    assert all(mcolors.is_color_like(color) for color in colors)

# -------------------- #
def test_pal_hex_reverse():
    normal = ncp.pal_hex("arsenic")
    reversed_colors = ncp.pal_hex("arsenic_r")
    assert reversed_colors == normal[::-1]

# -------------------- #
def test_pal_list():
    palettes = ncp.pal_list()
    assert isinstance(palettes, list)
    assert len(palettes) > 0
    assert palettes == sorted(palettes)
    assert "Arsenic" in palettes

# -------------------- #
def test_pal_show(monkeypatch):
    monkeypatch.setattr(plt, "show", lambda: None)
    ncp.pal_show("arsenic")
    assert len(plt.get_fignums()) > 0

# -------------------- #
def test_pal_all(monkeypatch):
    monkeypatch.setattr(plt, "show", lambda: None)
    ncp.pal_all()
    assert len(plt.get_fignums()) > 0

# -------------------- #
def test_pal_test(capsys):
    ncp.pal_test()
    captured = capsys.readouterr()
    assert "All palettes are valid!" in captured.out

# -------------------- #
def test_pal_sample():
    colors = ncp.pal_sample("arsenic", 5)
    assert isinstance(colors, list)
    assert len(colors) == 5
    assert all(len(color) == 4 for color in colors)

# -------------------- #
def test_pal_sample_reverse():
    normal = ncp.pal_sample("arsenic", 5)
    reversed_colors = ncp.pal_sample("arsenic", 5, reverse=True)
    assert reversed_colors[0] == pytest.approx(normal[-1])

# -------------------- #
def test_pal_demo(monkeypatch):
    monkeypatch.setattr(plt, "show", lambda: None)
    ncp.pal_demo("arsenic")
    assert len(plt.get_fignums()) > 0

# -------------------- #
def test_pal_demo_advanced_missing_dependency(monkeypatch):
    original_import = builtins.__import__

    def fake_import(name, *args, **kwargs):
        if name == "cartopy" or name.startswith("cartopy."):
            raise ImportError("Simulated missing dependency")
        return original_import(name, *args, **kwargs)
    
    monkeypatch.setattr(builtins, "__import__", fake_import)

    with pytest.raises(ImportError, match="optional Nicopal dependencies"):
        ncp.pal_demo_advanced("arsenic")

# -------------------- #
def test_pal_badge_all(capsys):
    ncp.pal_badge()
    captured = capsys.readouterr()
    assert "Nicopal palette badges" in captured.out
    assert "Badge definitions" in captured.out

# -------------------- #
def test_pal_badge_specific_palette(capsys):
    ncp.pal_badge("arsenic")
    captured = capsys.readouterr()
    assert "Arsenic" in captured.out
    assert "R-G Robust" in captured.out

# -------------------- #
def test_pal_badge_invalid_palette():
    with pytest.raises(ValueError, match="Unknown palette"):
        ncp.pal_badge("unknown_palette")

# -------------------- #
def test_pal_multiseq():
    cmap = ncp.pal_multiseq("arsenic", "boron", N=32)
    assert isinstance(cmap, mcolors.LinearSegmentedColormap)
    assert cmap.N == 32

# -------------------- #
def test_pal_multiseq_reverse():
    cmap = ncp.pal_multiseq("arsenic", "boron", N=32, reverse1=True, reverse2=True)
    assert isinstance(cmap, mcolors.LinearSegmentedColormap)

# -------------------- #
def test_pal_multiseq_invalid_palette():
    with pytest.raises(ValueError, match="not a sequential palette"):
        ncp.pal_multiseq("cobalt", "arsenic")
