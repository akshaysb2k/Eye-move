import numpy as np

def is_blinking(eye_coordinates):
    '''
    >>> print(is_blinking(((243, 314), (272, 312), (256, 310), (257, 315))))
    True
    >>> print(is_blinking(((213, 314), (272, 312), (100, 310), (257, 300))))
    False
    '''
    ratio_blinking = 0.2
    blinking = False

    major_axis = np.sqrt(
        (eye_coordinates[1][0] - eye_coordinates[0][0]) ** 2 + (eye_coordinates[1][1] - eye_coordinates[0][1]) ** 2)
    minor_axis = np.sqrt(
        (eye_coordinates[3][0] - eye_coordinates[2][0]) ** 2 + (eye_coordinates[3][1] - eye_coordinates[2][1]) ** 2)

    ratio = minor_axis / major_axis

    if ratio < ratio_blinking: blinking = True

    return blinking



def identify_key(key_points, coordinate_X, coordinate_Y):

    pressed_key = False
    # print('coordinatex coordinatey',coordinate_X, coordinate_Y)
    for key in range(0, len(key_points)):
        condition_1 = np.mean(np.array([coordinate_Y, coordinate_X]) > np.array(key_points[key][2]))
        condition_2 = np.mean(np.array([coordinate_Y, coordinate_X]) < np.array(key_points[key][3]))

        if int(condition_1 + condition_2) == 2:
            pressed_key = key_points[key][0]
            break

    return pressed_key



def take_radius_eye(eye_coordinates):
    '''
    >>> print(take_radius_eye(((243, 314), (272, 312), (256, 310), (257, 315))))
    5
    >>> print(take_radius_eye(((143, 314), (102, 312), (106, 310), (257, 315))))
    151
    '''
    radius = np.sqrt(
        (eye_coordinates[3][0] - eye_coordinates[2][0]) ** 2 + (eye_coordinates[3][1] - eye_coordinates[2][1]) ** 2)
    return int(radius)


if __name__ == "__main__":
    import doctest
    doctest.testmod()