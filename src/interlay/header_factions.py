"""Generic faction flags and SDK rating packing."""

ff_always_hide_label = 0x00000001
ff_max_rating_bits = 8
ff_max_rating_mask = 0x0000ff00


def max_player_rating(rating):
    return ((100 - rating) << ff_max_rating_bits) & ff_max_rating_mask
