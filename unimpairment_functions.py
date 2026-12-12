import pandas as pd
from extension_functions import unimpaired_flows, get_diversions
import numpy as np
from datetime import datetime

def unimpaired_11439501(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11439501 SF AMERICAN R NR KYBURZ TOTAL FLOW CA. Follows the logic from CS3_I_SFA066_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # Add differences in Caples, Silver, and Aloha storage and Caples, Silver, and Aloha evaporation, and subtracts Echo Lake Conduit flow

    # 11439501: South Fork American River near Kyburz (what we are unimpairing)
    # 11434500: Echo Lake Conduit
    # 11436950: Caples Lake
    # 11435900: Silver Lake
    # 11434900: Lake Aloha

    df_unimpaired = unimpaired_flows(df_gauge_data['11439501'],
                                     fl_storages=[df_gauge_data['11436950'].fillna(0), df_gauge_data['11435900'], df_gauge_data['11434900'].fillna(0)],
                                     fl_additions=[df_gauge_data['11436950_evap'].fillna(0), df_gauge_data['11435900_evap'], df_gauge_data['11434900_evap'].fillna(0)],
                                     fl_subtractions=[df_gauge_data['11434500']])

    return df_unimpaired


def unimpaired_11427500(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11427500 MF AMERICAN R A FRENCH MEADOWS CA. Follows the logic from CS3_I_FRMDW_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # Add differences in French Meadows storage, French Meadows evaporation, and French Meadows power plant and subtracts Duncan Creek Diversion

    # Calculate duncan creek diversion
    df_duncan_creek_diversions = get_diversions(df_gauge_data['11427700'], df_gauge_data['11427750'], 9.94, 10.5)

    # 11427500: Middle Fork American River at French Meadows (what we are unimpairing)
    # 11427400: French Meadows Reservoir
    # 11427200: French Meadows Power Plant
    # df_duncan_creek_diversions: Duncan Creek Diversions (previously calculated)
    df_unimpaired = unimpaired_flows(df_gauge_data['11427500'],
                                     fl_storages=[df_gauge_data['11427400']],
                                     fl_additions=[df_gauge_data['11427200'], df_gauge_data['11427400_evap']],
                                     fl_subtractions=[df_duncan_creek_diversions])

    return df_unimpaired


def unimpaired_11427760(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11427760 MF AMERICAN R AB MF PH NR FORESTHILL CA. Follows the logic from CS3_I_MFA036_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # Add differences in French Meadows storage, French Meadows evaporation, and French Meadows power plant

    # 11427760: Middle Fork American River above North Fork near Foresthill (what we are unimpairing)
    # 11427400: French Meadows Reservoir
    # 11427200: French Meadows Power Plant
    df_unimpaired = unimpaired_flows(df_gauge_data['11427760'],
                                     fl_storages=[df_gauge_data['11427400']],
                                     fl_additions=[df_gauge_data['11427200'], df_gauge_data['11427400_evap']],
                                     )

    return df_unimpaired


def unimpaired_11428000(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11428000 RUBICON R A RUBICON SPRINGS NR MEEKS BAY CA. Follows the logic from CS3_I_RUB047_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # Adds in Rubicon Rockbound Tunnel

    # 11428000: Rubicon River at Rubicon Springs (what we are unimpairing)
    # 11427940: Rubicon Rockbound Tunnel
    # fill na with zero because we dont want nans if that data is missing
    df_unimpaired = unimpaired_flows(df_gauge_data['11428000'],
                                     fl_additions=[df_gauge_data['11427940'].fillna(0)]
                                     )

    return df_unimpaired


def unimpaired_11428400(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11428400 L RUBICON R BL BUCK ISLAND DAM CA. Follows the logic from CS3_I_LRB004_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # Adds in Buck Loon Tunnel and subtracts Rubicon Rockbound Tunnel

    # 11428400: Little Rubicon River (what we are unimpairing)
    # 11428300: Buck Loon Tunnel
    # 11427940: Rubicon Rockbound Tunnel
    df_unimpaired = unimpaired_flows(df_gauge_data['11428400'],
                                     fl_additions=[df_gauge_data['11428300']],
                                     fl_subtractions=[df_gauge_data['11427940']],
                                     )

    return df_unimpaired


def unimpaired_11428800(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11428800 RUBICON R BL HELL HOLE DAM CA. Follows the logic from CS3_I_HHOLE_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # Adds in Hell Hole storage differences, Hell Hole evaporation, Middle Fork PH, and Buck Look Tunnel, and subtracts French Meadows power plant and Long Canyon Canal diversions

    # 11428800: Rubicon River below Hell Hole (what we are unimpairing)
    # 11428700: Hell Hole Reservoir
    # 11428600: Middle Fork PH
    # 11428300: Buck Look Tunnel
    # 11427200: French Meadows power plant
    # 11433060: South Fork Long Canyon Canal diversions
    # 11433080: North Fork Long Canyon Canal Diversions
    # fill the nans with zeros for the locations where we can skip if it is a nan
    df_unimpaired = unimpaired_flows(df_gauge_data['11428800'],
                                     fl_storages=[df_gauge_data['11428700']],
                                     fl_additions=[df_gauge_data['11428700_evap'], df_gauge_data['11428600'].fillna(0), df_gauge_data['11428300'].fillna(0)],
                                     fl_subtractions=[df_gauge_data['11427200'], df_gauge_data['11433060'].fillna(0), df_gauge_data['11433080'].fillna(0)],
                                     )

    return df_unimpaired


def unimpaired_11429500(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11429500 GERLE C BL LOON LK NR MEEKS BAY CA. Follows the logic from CS3_I_LOONL_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # Adds in Loon Lake storage differences and Loon Lake evaporation and subtracts Buck Look Tunnel

    # 11429500: Gerle Creek below Loon Lake (what we are unimpairing)
    # 11429340: Loon Lake PH
    # 11429350: Loon Lake
    # 11428300: Buck Look Tunnel

    # this will be when there is data for 11429340
    df_unimpaired_all = unimpaired_flows(df_gauge_data['11429500'],
                                     fl_storages=[df_gauge_data['11429350'].fillna(0)],
                                     fl_additions=[df_gauge_data['11429350_evap'].fillna(0), df_gauge_data['11429340'].fillna(0)],
                                     fl_subtractions=[df_gauge_data['11428300'].fillna(0)],
                                     )

    # this will be when there is no data for 11429340 but is reservoir data
    df_unimpaired_no_ph = unimpaired_flows(df_gauge_data['11429500'],
                                         fl_storages=[df_gauge_data['11429350'].fillna(0)],
                                         fl_additions=[df_gauge_data['11429350_evap'].fillna(0)],
                                         fl_subtractions=[df_gauge_data['11428300'].fillna(0)],
                                         )

    # combine these with the gauge data used when it is the only data
    df_unimpaired = np.where(~df_gauge_data['11429340'].isna(),
                             df_unimpaired_all,
                             np.where(~df_gauge_data['11429500'].isna() & ((df_gauge_data['11429350'].isna()) | (df_gauge_data['11429350'] == 0)),
                                      df_gauge_data['11429500'],
                                      df_unimpaired_no_ph))

    return df_unimpaired

def unimpaired_11430000(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11430000 SF RUBICON R BL GERLE C NR GEORGETOWN CA. Follows the logic from CS3_I_SFR006_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # Adds in Gerle Reservoir evap and Robbs Peak powerhouse and subtracts Gerle Creek below Loon Lake and Loon Lake powerhouse

    # 11430000: SF Rubicon River below Gerle Creek (what we are unimpairing)
    # 11429600: Gerle Reservoir
    # 11429300: Robbs Peak Powerhouse
    # 11429500: Gerle Creek below Loon Lake
    # 11429340: Loon Lake Powerhouse

    # if 11429600_evap, 11429300, or 11429340 are nans, just skip. so fill with zeros
    df_unimpaired = unimpaired_flows(df_gauge_data['11430000'],
                                     fl_additions=[df_gauge_data['11429600_evap'].fillna(0), df_gauge_data['11429300'].fillna(0)],
                                     fl_subtractions=[df_gauge_data['11429500'], df_gauge_data['11429340'].fillna(0)],
                                     )


    return df_unimpaired

def unimpaired_11433040(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11433040 PILOT C BL MUTTON CANYON NR GEORGETOWN CA. Follows the logic from CS3_I_STMPY_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # Adds in Stumpy Meadows storage differences, Stumpy Meadows evaporation and Georgetown divide ditch

    # 11433040: Pilot Creek below Mutton Canyon
    # EDN: Stumpy Meadows Reservoir
    # 11432000: Georgetown divide ditch

    # if any are nans, fill with zeros so they can be skipped
    df_unimpaired = unimpaired_flows(df_gauge_data['11433040'],
                                     fl_storages=[df_gauge_data['EDN'].fillna(0)],
                                     fl_additions=[df_gauge_data['EDN_evap'].fillna(0), df_gauge_data['11432000'].fillna(0)]
                                     )

    return df_unimpaired


def unimpaired_11433100(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11433100 LONG CANYON C NR FRENCH MEADOWS CA. Follows the logic from CS3_I_NCL003_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # Adds in North and South Fork Long Canyon Canal Diversions

    # 11433100: Long Canyon Creek near French Meadows
    # 11433060: South Fork Long Canyon Canal diversions
    # 11433080: North Fork Long Canyon Canal Diversions

    # if any are nans, fill with zeros so they can be skipped
    df_unimpaired = unimpaired_flows(df_gauge_data['11433100'],
                                     fl_additions=[df_gauge_data['11433060'].fillna(0), df_gauge_data['11433080'].fillna(0)]
                                     )

    return df_unimpaired


def unimpaired_11433300(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11433300 MF AMERICAN R NR FORESTHILL CA. Follows the logic from CS3_I_MFA025_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # 11433300: Middle Fork of the American near Foresthill (what we are unimpairing)
    # 11429350: Loon Lake
    # 11428700: Hell Hole
    # 11427400: French Meadows
    # EDN: Stumpy Meadows
    # 11432000: Georgetown divide ditch
    # 11429300: Robbs Peak powerhouse

    # if any are nans, fill with zeros so they can be skipped
    df_unimpaired = unimpaired_flows(df_gauge_data['11433300'],
                                     fl_storages=[df_gauge_data['11429350'].fillna(0), df_gauge_data['11428700'].fillna(0), df_gauge_data['11427400'].fillna(0), df_gauge_data['EDN'].fillna(0)],
                                     fl_additions=[df_gauge_data['11429350_evap'].fillna(0), df_gauge_data['11428700_evap'].fillna(0), df_gauge_data['11427400_evap'].fillna(0),
                                                   df_gauge_data['EDN_evap'].fillna(0), df_gauge_data['11432000'].fillna(0), df_gauge_data['11429300'].fillna(0)]
                                     )

    return df_unimpaired


def unimpaired_11433500(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11433500 MF AMERICAN R NR AUBURN CA. Follows the logic from CS3_I_MFA001_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # 11433500: Middle Fork of the American near Auburn (what we are unimpairing)
    # 11429350: Loon Lake
    # 11428700: Hell Hole
    # 11427400: French Meadows
    # EDN: Stumpy Meadows
    # 11432000: Georgetown divide ditch
    # 11429300: Robbs Peak powerhouse

    # if any are nans, fill with zeros so they can be skipped
    df_unimpaired = unimpaired_flows(df_gauge_data['11433500'],
                                     fl_storages=[df_gauge_data['11429350'].fillna(0), df_gauge_data['11428700'].fillna(0), df_gauge_data['11427400'].fillna(0), df_gauge_data['EDN'].fillna(0)],
                                     fl_additions=[df_gauge_data['11429350_evap'].fillna(0), df_gauge_data['11428700_evap'].fillna(0), df_gauge_data['11427400_evap'].fillna(0),
                                                   df_gauge_data['EDN_evap'].fillna(0), df_gauge_data['11432000'], df_gauge_data['11429300'].fillna(0)]
                                     )

    return df_unimpaired


def unimpaired_11435100(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11435100 PYRAMID C A TWIN BRIDGES CA. Follows the logic from CS3_I_ALOHA_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # 11435100: Pyramid creek (what we are unimpairing)
    # 11434900: Lake Aloha

    # if any are nans, fill with zeros so they can be skipped
    df_unimpaired = unimpaired_flows(df_gauge_data['11435100'],
                                     fl_storages=[df_gauge_data['11434900']],
                                     fl_additions=[df_gauge_data['11434900_evap'].fillna(0)]
                                     )

    return df_unimpaired


def unimpaired_11437000(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11437000 CAPLES LK OUTLET NR KIRKWOOD CA. Follows the logic from CS3_I_CAPLS_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # 11437000: Caples Lake outlet (what we are unimpairing)
    # 11436999: Caples release
    # 11437500: Caples Spill
    # 11436950: Caples Lake

    # first fill what is missing with release + spill
    df_gauge_data['11437000_EXT'] = df_gauge_data['11437000'].fillna(df_gauge_data['11436999'] + df_gauge_data['11437500'])

    # if any are nans, fill with zeros so they can be skipped
    df_unimpaired = unimpaired_flows(df_gauge_data['11437000_EXT'],
                                     fl_storages=[df_gauge_data['11436950']],
                                     fl_additions=[df_gauge_data['11436950_evap']]
                                     )

    return df_unimpaired


def unimpaired_11436000(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11436000 SILVER LK OUTLET NR KIRKWOOD CA. Follows the logic from CS3_I_SILVR_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # 11436000: Silver Lake outlet (what we are unimpairing)
    # 11435900: Silver Lake

    # calcualte seepage for different storages
    df_seepage = pd.DataFrame(np.arange(0, 10.1, 0.1), columns=['Storage'])
    df_seepage['Seepage'] = 0.02733 * (df_seepage['Storage'] ** 2) - 0.13408 * df_seepage['Storage'] + 0.01
    df_seepage.loc[df_seepage['Storage'] < 5, 'Seepage'] = 0
    df_seepage['Storage'] = df_seepage['Storage'].round(1)

    # match based on the storage
    # this will get the largest value below or equal to the storage value
    df_gauge_data['11435900_seepage'] = (np.floor(df_gauge_data[['11435900']] * 10) / 10).merge(df_seepage, how='left', left_on='11435900', right_on='Storage')['Seepage'].values

    # if any are nans, fill with zeros so they can be skipped
    df_unimpaired = unimpaired_flows(df_gauge_data['11436000'],
                                     fl_storages=[df_gauge_data['11435900'].fillna(0)],
                                     fl_additions=[df_gauge_data['11435900_evap'].fillna(0), df_gauge_data['11435900_seepage']]
                                     )

    return df_unimpaired


def unimpaired_11426190(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11426190 LAKE VALLEY CN NR EMIGRANT GAP  CA. Follows the logic from CS3_I_LKVLY_Rev2022F

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # 11426190: Lake Valley canal (what we are unimpairing)
    # 11426170: Lake Valley
    # YB236: Fish release from lake valley canal

    df_unimpaired = unimpaired_flows(df_gauge_data['11426190'],
                                     fl_storages=[df_gauge_data['11426170']],
                                     fl_additions=[df_gauge_data['11426170_evap'], df_gauge_data['YB236']]
                                     )

    return df_unimpaired


def unimpaired_11427000(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11427000 NF AMERICAN R A NORTH FORK DAM  CA. Follows the logic from CS3_I_LKVLY_Rev2022F

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # 11427000: North Fork american river at north fork dam (what we are unimpairing)
    # 11426170: Lake Valley
    # 11426190: Lake valley canal

    df_unimpaired = unimpaired_flows(df_gauge_data['11427000'],
                                     fl_storages=[df_gauge_data['11426170']],
                                     fl_additions=[df_gauge_data['11426170_evap'], df_gauge_data['11426190']]
                                     )

    return df_unimpaired


def unimpaired_11426500(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11426500 NF AMERICAN R NR COLFAX  CA. Follows the logic from CS3_I_LKVLY_Rev2022F

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # 11426500: North Fork American river near Colfax (what we are unimpairing)
    # 11426170: Lake Valley
    # 11426190: Lake valley canal

    df_unimpaired = unimpaired_flows(df_gauge_data['11426500'],
                                     fl_storages=[df_gauge_data['11426170']],
                                     fl_additions=[df_gauge_data['11426170_evap'], df_gauge_data['11426190']]
                                     )

    return df_unimpaired


def unimpaired_11441000(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11441000 SILVER C A UNION VALLEY CA. Follows the logic from CS3_I_UNVLY_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # 11441000: Silver Creek at Union Valley (what we are unimpairing)
    # 11441002: Union Valley powerhouse
    # 11441001: Union Valley Reservoir
    # 11440900: Jones Fork power plant
    # 11429300: Robbs Peak powerhouse

    # 11441001_spill: Union Valley Spill
    df_gauge_data['11441001_spill'] = pd.Series(np.where((df_gauge_data['11441001'] < 225) | (df_gauge_data['11441001'].isna()), 0, np.nan), index=df_gauge_data.index)

    df_unimpaired = unimpaired_flows(df_gauge_data['11441002'],
                                     fl_storages=[df_gauge_data['11441001'].fillna(0)],
                                     fl_additions=[df_gauge_data['11441001_spill'], df_gauge_data['11441001_evap'].fillna(0)],
                                     fl_subtractions=[df_gauge_data['11440900'].fillna(0), df_gauge_data['11429300'].fillna(0)],
                                     )

    # this location is the default
    df_final = df_gauge_data['11441000']

    # where it is missing, filled with the calculate unimpaired flows
    df_final.fillna(df_unimpaired, inplace=True)

    return df_final


def unimpaired_11441500(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11441500 SF SILVER C NR ICE HOUSE CA. Follows the logic from CS3_I_ICEHS_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # 11441500: North Fork American river near Colfax (what we are unimpairing)
    # 11441100: Ice House Reservoir
    # 11440900: Jones Fork power plant, uses different data than other locations

    df_unimpaired = unimpaired_flows(df_gauge_data['11441500'],
                                     fl_storages=[df_gauge_data['11441100'].fillna(0)],
                                     fl_additions=[df_gauge_data['11440900'].fillna(0), df_gauge_data['11441100_evap'].fillna(0)],
                                     )

    return df_unimpaired


def unimpaired_11443500(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11443500 SF AMERICAN R NR CAMINO CA. Follows the logic from CS3_I_SFA040_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # 11443500: South fork of the american near camino (what we are unimpairing)
    # 11443501: South fork of the american near camino + american river flume near camino
    # 11443460: South fork of the american
    # El Dorado: el dorado export
    # 11429300: Robbs Peak powerhouse
    # 11434500: Echo Lake Conduit
    # 11436950: Caples Lake
    # 11435900: Silver Lake
    # 11434900: Lake Aloha
    # 11441001: Union Valley Reservoir
    # 11441100: Ice House Reservoir
    # 11443450: Slab Creek Reservoir

    df_location = df_gauge_data['11443500'] + df_gauge_data['11443460'].fillna(0)
    df_location.loc[datetime(1922,10,31): datetime(1964, 11, 30)] = df_gauge_data.loc[datetime(1922,10,31): datetime(1964, 11, 30), '11443501']

    df_unimpaired = unimpaired_flows(df_location,
                                     fl_storages=[df_gauge_data['11436950'].fillna(0), df_gauge_data['11435900'].fillna(0), df_gauge_data['11434900'].fillna(0), df_gauge_data['11441001'].fillna(0),
                                                  df_gauge_data['11441100'].fillna(0), df_gauge_data['11443450'].fillna(0)],
                                     fl_additions=[df_gauge_data['11436950_evap'].fillna(0), df_gauge_data['11435900_evap'].fillna(0), df_gauge_data['11434900_evap'].fillna(0),
                                                   df_gauge_data['11441001_evap'].fillna(0), df_gauge_data['11441100_evap'].fillna(0), df_gauge_data['El Dorado'].fillna(0)],
                                     fl_subtractions=[df_gauge_data['11429300'].fillna(0), df_gauge_data['11434500'].fillna(0)]
                                     )

    df_unimpaired.loc[datetime(1921, 10, 31): datetime(1922, 9, 30)] = np.nan
    df_unimpaired.loc[datetime(1967,10, 31): datetime(1973, 9, 30)] = np.nan

    return df_unimpaired


def unimpaired_11444500(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11444500 SF AMERICAN R NR PLACERVILLE CA. Follows the logic from CS3_I_SFA040_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # 11444500: South fork of the american (what we are unimpairing)
    # El Dorado: el dorado export
    # 11429300: Robbs Peak powerhouse
    # 11434500: Echo Lake Conduit
    # 11436950: Caples Lake
    # 11435900: Silver Lake
    # 11434900: Lake Aloha
    # 11441001: Union Valley Reservoir
    # 11441100: Ice House Reservoir
    # 11443450: Slab Creek Reservoir

    df_unimpaired = unimpaired_flows(df_gauge_data['11444500'],
                                     fl_storages=[df_gauge_data['11436950'].fillna(0), df_gauge_data['11435900'].fillna(0), df_gauge_data['11434900'].fillna(0), df_gauge_data['11441001'].fillna(0),
                                                  df_gauge_data['11441100'].fillna(0), df_gauge_data['11443450'].fillna(0)],
                                     fl_additions=[df_gauge_data['11436950_evap'].fillna(0), df_gauge_data['11435900_evap'].fillna(0), df_gauge_data['11434900_evap'].fillna(0),
                                                   df_gauge_data['11441001_evap'].fillna(0), df_gauge_data['11441100_evap'].fillna(0), df_gauge_data['El Dorado'].fillna(0)],
                                     fl_subtractions=[df_gauge_data['11429300'].fillna(0), df_gauge_data['11434500'].fillna(0)]
                                    )

    return df_unimpaired


def unimpaired_11444201(df_gauge_data):
    """
    Calculate the unimpaired flow for USGS 11444201 ROCK C NR PLACERVILLE CA. Follows the logic from CS3_I_RCK001_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # 11444201: Rock Creek near placerville (what we are unimpairing)
    # 11444280: Rock Creek

    df_unimpaired = unimpaired_flows(df_gauge_data['11444201'],
                                     fl_additions=[df_gauge_data['11444280']]
                                     )

    return df_unimpaired


def unimpaired_calsim3(df_gauge_data):
    """
    Calculate the unimpaired flow for CALCULATED UNIMPAIRED FLOW AT FAIR OAKS. Follows the logic from CS3_I_FOLSM_Rev2022G

    Parameters
    ----------
    df_gauge_data: dataframe
        Gauge data that contains the current station and all needed to unimpair the flows. in TAF

    Returns
    -------
    df_unimpaired: dataframe
        Unpaired flow for current station
    """

    # 11446500: Fair Oaks
    # YB90: South Canal below Wise powerhouse
    # YB91: Lower Greeley Canal
    # 11425416: Newcastle
    # 11434500: Echo Lake Conduit
    # PCWA Pump Station
    # El Dorado: el dorado export
    # 11432000: GD Ditch
    # 11426190: Lake Valley Canal
    # EID Diversions
    # Folsom Diversions
    # Folsom South Canal
    # 11426170: Lake Valley
    # 11436950: Caples Lake
    # 11435900: Silver Lake
    # 11434900: Lake Aloha
    # 11441001: Union Valley Reservoir
    # 11441100: Ice House Reservoir
    # 11443450: Slab Creek Reservoir
    # EDN: Stumpy Meadows
    # 11429350: Loon Lake
    # 11427400: French Meadows Reservoir
    # 11428700: Hell Hole Reservoir
    # Folsom: Folsom storage
    # NAT: Natoma storage

    # there is a timeseries that is max(11425416, YB90-YB91) for Dec 2017 and before and 11425416+11433930 Jan 2018 and on
    df_temporary = df_gauge_data['YB90'] - df_gauge_data['YB91']
    df_temporary = pd.concat([df_temporary, df_gauge_data['11425416']], axis=1).max(axis=1)
    df_temporary.loc[datetime(2018,1,31):] = df_gauge_data['11425416'].loc[datetime(2018,1,31):] + df_gauge_data['11433930'].loc[datetime(2018,1,31):]

    # this timeseries is just scaled
    df_gd_ditch_returns = df_gauge_data['11432000'] * 0.8 * 0.25

    df_unimpaired = unimpaired_flows(df_gauge_data['11446500'],
                                     fl_storages=[df_gauge_data['11426170'].fillna(0), df_gauge_data['11436950'].fillna(0), df_gauge_data['11435900'].fillna(0), df_gauge_data['11434900'].fillna(0),
                                                  df_gauge_data['11441001'].fillna(0), df_gauge_data['11441100'].fillna(0), df_gauge_data['11443450'].fillna(0), df_gauge_data['EDN'].fillna(0),
                                                  df_gauge_data['11429350'].fillna(0), df_gauge_data['11427400'].fillna(0), df_gauge_data['11428700'].fillna(0), df_gauge_data['Folsom'].fillna(0),
                                                  df_gauge_data['NAT'].fillna(0)],
                                     fl_additions=[df_gauge_data['11426170_evap'].fillna(0), df_gauge_data['11436950_evap'].fillna(0), df_gauge_data['11435900_evap'].fillna(0),
                                                   df_gauge_data['11434900_evap'].fillna(0), df_gauge_data['11441001_evap'].fillna(0), df_gauge_data['11441100_evap'].fillna(0),
                                                   df_gauge_data['EDN_evap'].fillna(0), df_gauge_data['11429350_evap'].fillna(0), df_gauge_data['11427400_evap'].fillna(0),
                                                   df_gauge_data['11428700_evap'].fillna(0), df_gauge_data['Folsom_evap'].fillna(0), df_gauge_data['NAT_evap'].fillna(0),
                                                   df_gauge_data['PCWA Pump Station'], df_gauge_data['El Dorado'], df_gauge_data['11432000'], df_gauge_data['11426190'],
                                                   df_gauge_data['EID Diversions'], df_gauge_data['Folsom Diversions'], df_gauge_data['Folsom South Canal']],
                                     fl_subtractions=[df_temporary, df_gauge_data['11434500'], df_gd_ditch_returns])

    return df_unimpaired

######################################################
#### Region : "Sacramento Other"                   ###
######################################################

def unimpaired_11374100(df_gauge_data):  #I_BCN010
    """
    Calculate the unimpaired flow for USGS 11374100  Bear Creek near Millville   - No reservior

    """
    df_unimpaired = unimpaired_flows(df_gauge_data['11374100'])   ### no reservior - no subtraction - no ET
    return df_unimpaired

def unimpaired_11375810(df_gauge_data):  # I_CWD018
    """
    Calculate the unimpaired flow for USGS 11375810  Cottonwood Creek near Olinda   - No reservior

    """

    df_unimpaired = unimpaired_flows(df_gauge_data['11375810'])   ### no reservior - no subtraction - no ET
    return df_unimpaired

def unimpaired_11375870(df_gauge_data):  #I_SCW008
    """
    Calculate the unimpaired flow for USGS 11375870  SF Cottonwood Creek near Olinda   - No reservior

    """
    df_unimpaired = unimpaired_flows(df_gauge_data['11375870'])   ### no reservior - no subtraction - no ET
    return df_unimpaired

def unimpaired_11379500(df_gauge_data):   #I_ELD027
    """
    Calculate the unimpaired flow for USGS 11379500  Elder Creek near Paskenta   - No reservior

    """
    df_unimpaired = unimpaired_flows(df_gauge_data['11379500'])   ### no reservior - no subtraction - no ET
    return df_unimpaired

def unimpaired_11390000(df_gauge_data):  #I_BTC048
    """
    Calculate the unimpaired flow for USGS 11390000  Butte Creek near Chico   - No reservior

    """
    df_unimpaired = unimpaired_flows(df_gauge_data['11390000'], fl_subtractions=[df_gauge_data['11389800'].fillna(0)])   ### no reservior - no ET
    return df_unimpaired

def unimpaired_Epark(df_gauge_data):  #I_EPARK
    """
    Calculate the unimpaired flow for inflow to Epark   - No reservior

    """
    df_unimpaired = unimpaired_flows(df_gauge_data['Epark'])   ### no reservior - no ET
    return df_unimpaired

def unimpaired_SGRGE_IN(df_gauge_data):  #I_SGRGE
    """
    Calculate the unimpaired flow for SGRGE Inflow - No reservior

    """
    df_unimpaired = unimpaired_flows(df_gauge_data['SGRGE_IN'], fl_subtractions=[df_gauge_data['EPARK_RE'].fillna(0)])   ### no reservior - no ET
    return df_unimpaired


def unimpaired_11407500(df_gauge_data):   #I_HON021
    """
    Calculate the unimpaired flow for USGS 11407500  S HONCUT C NR BANGOR CA   - No reservior

    """
    df_unimpaired = unimpaired_flows(df_gauge_data['11407500'])   ### no reservior - no subtraction - no evaporation
    return df_unimpaired


def unimpaired_11379000(df_gauge_data):   #I_ANT011
    """
    Calculate the unimpaired flow for USGS 11379000  Antelope Creek near Red Bluff   - No reservior

    """
    df_unimpaired = unimpaired_flows(df_gauge_data['11379000'])   ### no reservior - no subtraction - no ET
    return df_unimpaired

def unimpaired_11381500(df_gauge_data):  #I_MLC006
    """
    Calculate the unimpaired flow for USGS 11381500   Mill Creek near Los Molinos   - No reservior

    """
    df_unimpaired = unimpaired_flows(df_gauge_data['11381500'])   ### no reservior - no subtraction - no ET
    return df_unimpaired
    
def unimpaired_11383500(df_gauge_data):  #I_DRC012
    """
    Calculate the unimpaired flow for USGS 11383500   Deer Creek near Vina   - No reservior

    """
    df_unimpaired = unimpaired_flows(df_gauge_data['11383500'])   ### no reservior - no subtraction - no ET
    return df_unimpaired

def unimpaired_SHA(df_gauge_data):   #I_SHSTA
    """
    Calculate the unimpaired flow for Lake shasta Resevoir

    """
    ###  (1942 - 1944)
    #Sacramento River at Keswick minus 1.8 percent of the accretion between Sacramento River at Keswick and Sacramento River at Red Bluff
    #plus any increase in Shasta Lake storage plus reservoir evaporation.  (1942 - 1944)
    #primary function when all three are available
    #df_accretion1 = df_gauge_data.loc["1942-10-01":"1943-12-31",'11378000'] - df_gauge_data.loc["1942-10-01":"1943-12-31","11370500"]   #   
    df_accretion1 = df_gauge_data['11378000'] - df_gauge_data["11370500"]                
    df_accretion1[df_accretion1 < 0] = 0
    df_accretion1 = 0.018 * df_accretion1
    
    df_unimpaired = unimpaired_flows(df_gauge_data['11370500'],   
                                     fl_storages=[df_gauge_data['SHA'].fillna(0)],       
                                     fl_additions=[df_gauge_data['SHA_evap'].fillna(0)],  
                                     fl_subtractions=[df_accretion1.fillna(0)],#
                                     )
    ###  (1921 - 1925)
    #•	October 1921 to September 1925: 1957 Joint Hydrology Study.
    df_unimpaired.loc[:"1925-09-30"] = (df_gauge_data.loc[:"1925-09-30", '1957-JHS-Shsta'])
    
    ###•	October 1925 to September 1942
    #Sacramento River at Kennett plus 2.5 percent of the accretion 
    #between Sacramento River at Kennett and Sacramento River at Red Bluff.
    
    df_accretion2 = df_gauge_data['11378000'] - df_gauge_data["11369500"]                
    df_accretion2[df_accretion2 < 0] = 0
    df_accretion2 = 0.025 * df_accretion2
    Kennett = df_gauge_data["11369500"]  + df_accretion2
    df_unimpaired.loc["1925-10-01":"1942-09-30"] = Kennett.loc["1925-10-01":"1942-09-30"]
    
    # January 1944 to current: Reclamation reports of reservoir operations.
    df_unimpaired.loc["1944-01-01":] = (df_gauge_data.loc["1944-01-01":, 'Reservoir-Ops-Shsta'])
    
    return df_unimpaired

def unimpaired_11374000(df_gauge_data):   #I_COW014
    """
    Calculate the unimpaired flow for USGS 11374000   Cow Creek near Millville    - No reservior

    """
    df_unimpaired = unimpaired_flows(df_gauge_data['11374000'])   ### no reservior - no subtraction - no ET
    return df_unimpaired

def unimpaired_11376550(df_gauge_data):  #I_BTL006
    """
    Calculate the unimpaired flow for   Battle Creek  - No Storage

    """
    # 1922-1940  regression with Mill creek
    # 1941-1961   USGS 11376500 BATTLE C NR COTTONWOOD  CA (Gaged flows do not include diversions to fish hatchery (estimated to be 60 cfs year round))
    days_in_month = df_gauge_data.index.days_in_month
    fish_hatchery_div =   pd.Series(60 * days_in_month * 0.00198347,index=df_gauge_data.index)   # cfs to TAF
    df_unimpaired = unimpaired_flows(df_gauge_data['11376500'],   #       #
                                     fl_additions=[fish_hatchery_div])
    
    df_unimpaired.loc["1961-10-31":] = (df_gauge_data.loc["1961-10-31":, '11376550'])
    return df_unimpaired

def unimpaired_11377500(df_gauge_data):    #I_PYN001
    """
    Calculate the unimpaired flow for USGS 11377500 PAYNES C NR RED BLUFF  CA - No Storage

    """
    df_unimpaired = unimpaired_flows(df_gauge_data['11377500'])   ### no reservior - no subtraction - no ET
    return df_unimpaired

def unimpaired_MNS(df_gauge_data):       # I_MNS000   - no need- dependent on other 
    """
    Calculate the unimpaired flow for Minor Northeast Streams- No gauge data

    """

def unimpaired_11525500(df_gauge_data):  # I_TRNTY and I_LWSTN
    """
    Calculate the unimpaired flow for USGS 11525500 TRINITY R A LEWISTON C (used for both Trinity inflow and Lewistion Inflow)

    """
    df_unimpaired = unimpaired_flows(df_gauge_data['11525500'],
                                     fl_storages=[df_gauge_data['CLE'].fillna(0),df_gauge_data['LEW'].fillna(0)],
                                     fl_additions=[df_gauge_data['CLE_evap'].fillna(0),df_gauge_data['LEW_evap'].fillna(0),df_gauge_data['11525430'].fillna(0)])
      
    return df_unimpaired

def unimpaired_11382000 (df_gauge_data):   # I_THM028
    """
    Calculate the unimpaired flow for USGS 11382000 THOMES C A PASKENTA CA- No Storage

    """
    df_unimpaired = unimpaired_flows(df_gauge_data['11382000'])   ### no reservior - no subtraction - no ET
    return df_unimpaired

def unimpaired_11372000(df_gauge_data):   # I_CLR011  and   I_WKYTN
    """
    Calculate the unimpaired flow for USGS 11372000 CLEAR CK NR IGO CA   AND whiskeytown

    """
    df_unimpaired = unimpaired_flows(df_gauge_data['11372000'].clip(lower=0),
                                     fl_storages=[df_gauge_data['WHI'].fillna(0).clip(lower=0)],
                                     fl_additions=[df_gauge_data['WHI_evap'].fillna(0).clip(lower=0),df_gauge_data['Whiskeytown Deliveries'].fillna(0).clip(lower=0),df_gauge_data['11371600'].fillna(0).clip(lower=0)],
                                     fl_subtractions=[df_gauge_data['11525430'].fillna(0).clip(lower=0)])

    return df_unimpaired

def unimpaired_11384000(df_gauge_data):   # I_BCC014
    """
    Calculate the unimpaired flow for USGS 11384000 BIG CHICO C NR CHICO CA- No Storage

    """
    df_unimpaired = unimpaired_flows(df_gauge_data['11384000'])   ### no reservior - no subtraction - no ET
    return df_unimpaired

def unimpaired_A04280(df_gauge_data):    # I_LCC038 and I_LDC029
    """
    Calculate the unimpaired flow for DWR A04280 Little Chico Creek near Chico - No Storage

    """
    df_unimpaired = unimpaired_flows(df_gauge_data['A04280'],fl_additions=[df_gauge_data['Div-A04910'].fillna(0)])   
    return df_unimpaired

def unimpaired_11451000(df_gauge_data):   # I_CLRLK
    """
    Calculate the unimpaired flow for USGS 11451000 CACHE C NR LOWER LAKE CA

    """
    df_unimpaired = unimpaired_flows(df_gauge_data['11451000'],
                                     fl_storages=[df_gauge_data['ClearLake'].fillna(0)],
                                     fl_additions=[df_gauge_data['11451000_evap'].fillna(0)])   
    return df_unimpaired

def unimpaired_11454000(df_gauge_data):   #I_PTH070 and 
    """
    Calculate the unimpaired flow for  Putah creek

    """
    df_unimpaired = unimpaired_flows(df_gauge_data['11454000'],
                                     fl_storages=[df_gauge_data['11453900'].fillna(0).clip(lower=0)],
                                     fl_additions=[df_gauge_data['11453900_evap'].fillna(0),df_gauge_data['PTH-Upstream-Depletion'].fillna(0)])   
    return df_unimpaired

def unimpaired_BRE(df_gauge_data):     # I_BRC003
    """
    Calculate the unimpaired flow for LK BERRYESSA

    """
    df_unimpaired = unimpaired_flows(df_gauge_data['BERRYESSA-RELEASE'],  # BERRYESSA-RELEASE' from cdec
                                     fl_storages=[df_gauge_data['11453900'].fillna(0)],
                                     fl_additions=[df_gauge_data['11453900_evap'].fillna(0),df_gauge_data['PTH-Upstream-Depletion'].fillna(0)])   
    return df_unimpaired

def unimpaired_BLKBT(df_gauge_data):   # I_BLKBT
    """
    Calculate the unimpaired flow for Local inflow to Black Butte Reservoir

    """
    df_unimpaired = df_gauge_data['BlackButte_IN'] - df_gauge_data['SGRGE_RE']  
    return df_unimpaired

def unimpaired_11451300(df_gauge_data):    #I_INDVL
    """
    Calculate the unimpaired flow for USGS 11451300  NF Cache C NR Clear Lake Oaks CA 

    """  
    df_unimpaired = unimpaired_flows(df_gauge_data['11451300'],
                                     fl_storages=[df_gauge_data['INV'].fillna(0)],
                                     fl_additions=[df_gauge_data['INDVL_evap'].fillna(0)])  
    return df_unimpaired