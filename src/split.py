def split(player):
    """Splits the player's hand into two hands if possible.

    Args:
        player_hand (list): The current hand of the player.
        card (str): The card to move to the new hand.

    Returns:
        tuple: A tuple containing the two new hands (list, list).
    """
    if len(player) != 2:
        raise ValueError("Can only split a hand with two cards.")

    new_hand = [player]
    return new_hand