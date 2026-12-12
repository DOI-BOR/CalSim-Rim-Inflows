import pandas as pd
import numpy as np
from extension_functions import create_final_flow_plots, area_scale, remove_negatives_timeseries
from datetime import datetime

def I_DCC010(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_DCC010

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11427700']

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_DCC010'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1961, 2025)), 'I_DCC010')


def I_FRMDW(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_FRMDW

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11427500']

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_FRMDW'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1966, 2008)) + list(range(2009, 2024)), 'I_FRMDW')


def I_MFA036(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_MFA036

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11427760']

    # subtract upstream
    df_location = df_location - df_rim_inflows['I_FRMDW'] - df_rim_inflows['I_DCC010']

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_MFA036'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1966, 2008)), 'I_MFA036')


def I_RUB047(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_RUB047

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already
    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11428000']

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_RUB047'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1957, 1987)), 'I_RUB047')


def I_LRB004(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_LRB004

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already
    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11428400']

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_LRB004'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1991, 2016)), 'I_LRB004')


def I_HHOLE(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_HHOLE

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11428800']

    # subtract upstream
    df_location = df_location - df_rim_inflows['I_LRB004'] - df_rim_inflows['I_RUB047']

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_HHOLE'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1966, 2008)) + list(range(2009, 2025)), 'I_HHOLE')


def I_LOONL(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_LOONL

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11429500']

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_LOONL'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1963, 2025)), 'I_LOONL')


def I_SFA066(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_SFA066

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11439501']

    # subtract upstream
    df_location = df_location - df_rim_inflows['I_CAPLS'] - df_rim_inflows['I_SILVR'] - df_rim_inflows['I_ALOHA'] - df_rim_inflows['I_PYR001']

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # scaled by the water shed factors
    df_location = df_location * 0.443

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_SFA066'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1923, 2025)), 'I_SFA066')


def I_SFR006(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_SFR006

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11430000']

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # scaled by the water shed factors
    df_location = df_location * 0.401

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_SFR006'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1963, 2022)), 'I_SFR006')


def I_GERLE(df_extended_data, df_rim_inflows):
    """
        Calculate the final rim inflow for CalSim. Location: I_GERLE

        Parameters
        ----------
        df_extended_data: dataframe
            Dataframe of extended (and unimpaired where relevant) data to pull from
        df_rim_inflows: dataframe
            Dataframe of rim inflows that have been calculated already

        Returns
        -------
        None
        """

    # pull out the relevant station
    df_location = df_rim_inflows['I_SFR006']

    # scale it based on area change
    df_location = area_scale(df_location, d_area_1=0.599, d_area_2=0.401)

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_GERLE'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1963, 2022)), 'I_GERLE')


def I_STMPY(df_extended_data, df_rim_inflows):
    """
        Calculate the final rim inflow for CalSim. Location: I_STMPY

        Parameters
        ----------
        df_extended_data: dataframe
            Dataframe of extended (and unimpaired where relevant) data to pull from
        df_rim_inflows: dataframe
            Dataframe of rim inflows that have been calculated already

        Returns
        -------
        None
        """

    # pull out the relevant station
    df_location = df_extended_data['11433040']

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # scaled by the water shed factors
    df_location = df_location * 0.716

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_STMPY'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1962, 2018)) + list(range(2019, 2025)), 'I_STMPY')


def I_PLC007(df_extended_data, df_rim_inflows):
    """
        Calculate the final rim inflow for CalSim. Location: I_PLC007

        Parameters
        ----------
        df_extended_data: dataframe
            Dataframe of extended (and unimpaired where relevant) data to pull from
        df_rim_inflows: dataframe
            Dataframe of rim inflows that have been calculated already

        Returns
        -------
        None
        """

    # pull out the relevant station
    df_location = df_extended_data['11433040']

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # scaled by the water shed factors
    df_location = df_location * 0.284

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_PLC007'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1962, 2018)) + list(range(2019, 2025)), 'I_PLC007')


def I_NLC003(df_extended_data, df_gauge_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_NLC003

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11433100']

    # scaled by the water shed factors
    df_location = df_location * 0.15

    # we want the max of the scaled unimpaired data and this gauge location
    df_location = pd.concat([df_location, df_gauge_data['11433080']], axis=1).max(axis=1)

    # trim off the first date that gets added
    df_location = df_location.iloc[1:]

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_NLC003'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1967, 1993)), 'I_NLC003')

def I_SLC003(df_extended_data, df_gauge_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_SLC003

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11433100']

    # scaled by the water shed factors
    df_location = df_location * 0.27

    # we want the max of the scaled unimpaired data and this gauge location
    df_location = pd.concat([df_location, df_gauge_data['11433060']], axis=1).max(axis=1)

    # trim off the first date that gets added
    df_location = df_location.iloc[1:]

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_SLC003'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1967, 1993)), 'I_SLC003')


def I_LNG012(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_LNG012

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11433100_AMF']

    df_location = df_location - df_rim_inflows['I_NLC003'] - df_rim_inflows['I_SLC003']

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_LNG012'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1967, 1993)), 'I_LNG012')


def I_RUB002(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_RUB002

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # these are just all zero
    df_rim_inflows['I_RUB002'] = 0

def I_NMA003(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_NMA003

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11433260']

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_NMA003'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1966, 1986)), 'I_NMA003')


def I_MFA025(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_MFA025

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11433300']

    # subtract upstream
    df_location = (df_location - df_rim_inflows['I_FRMDW'] - df_rim_inflows['I_RUB002'] - df_rim_inflows['I_PLC007'] - df_rim_inflows['I_STMPY'] - df_rim_inflows['I_LNG012'] -
                   df_rim_inflows['I_SLC003'] - df_rim_inflows['I_NLC003'] - df_rim_inflows['I_SFR006'] - df_rim_inflows['I_LOONL'] - df_rim_inflows['I_LRB004'] - df_rim_inflows['I_RUB047']
                   - df_rim_inflows['I_HHOLE'] - df_rim_inflows['I_NMA003'] - df_rim_inflows['I_MFA036'] - df_rim_inflows['I_DCC010'] - df_rim_inflows['I_GERLE'])

    # redistribute any negatives
    df_location = remove_negatives_timeseries(df_location.to_frame('temporary'))['temporary']

    # watershed factor
    df_location = df_location * 0.853

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_MFA025'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1959, 2025)), 'I_MFA025')


def I_MFA023(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_MFA023

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_rim_inflows['I_MFA025']

    # scale it based on area change
    df_location = area_scale(df_location, d_area_1=0.147, d_area_2=0.853)

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_MFA023'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1959, 2025)), 'I_MFA023')


def I_MFA001(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_MFA001

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11433500']

    # subtract upstream
    df_location = (df_location - df_rim_inflows['I_FRMDW'] - df_rim_inflows['I_RUB002'] - df_rim_inflows['I_PLC007'] - df_rim_inflows['I_STMPY'] - df_rim_inflows['I_LNG012'] -
                   df_rim_inflows['I_SLC003'] - df_rim_inflows['I_NLC003'] - df_rim_inflows['I_SFR006'] - df_rim_inflows['I_LOONL'] - df_rim_inflows['I_LRB004'] - df_rim_inflows['I_RUB047']
                   - df_rim_inflows['I_HHOLE'] - df_rim_inflows['I_NMA003'] - df_rim_inflows['I_MFA036'] - df_rim_inflows['I_DCC010'] - df_rim_inflows['I_GERLE'] - df_rim_inflows['I_MFA023']
                   - df_rim_inflows['I_MFA025'])

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_MFA001'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1921, 1986)), 'I_MFA001')


def I_ALOHA(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_ALOHA

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11435100_B']

    # first year gets the data from the A extension
    df_location.iloc[:12] = df_extended_data['11435100_A'].iloc[:12]

    # cale by watershed
    df_location = df_location * 0.384

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_ALOHA'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(2012, 2022)), 'I_ALOHA')


def I_PYR001(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_PYR001

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11435100_B']

    # first year gets the data from the A extension
    df_location.iloc[:12] = df_extended_data['11435100_C'].iloc[:12]

    # cale by watershed
    df_location = df_location * 0.616

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_PYR001'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(2012, 2022)), 'I_PYR001')


def I_CAPLS(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_CAPLS

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11437000_B']

    # first year gets the data from the A extension
    df_location.iloc[:12] = df_extended_data['11437000_A'].iloc[:12]

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_CAPLS'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1923, 1993)) + list(range(1998, 2025)), 'I_CAPLS')


def I_SILVR(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_SILVR

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11436000']

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_SILVR'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1923, 2025)), 'I_SILVR')


def I_LKVLY(df_unimpaired_data, df_full_data, df_rim_inflows, df_factors):
    """
    Calculate the final rim inflow for CalSim. Location: I_LKVLY

    Parameters
    ----------
    df_unimpaired_data: dataframe
        Dataframe of unimpaired data to pull from
    df_full_data: dataframe
        Dataframe of the gauge data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already
    df_factors: dataframe
        Watershed factors

    Returns
    -------
    None
    """

    df_nf_american = df_unimpaired_data['11427000'] * df_factors[df_factors['Location'] == 'I_LKVLY']['Factor'].iloc[0]

    df_nf_american.fillna(df_unimpaired_data['11426500'] * df_factors[df_factors['Location'] == 'I_LKVLY']['Factor'].iloc[0] * 1.070, inplace=True)

    df_lake_valley_canal = df_unimpaired_data['11426190'] * df_factors[df_factors['Location'] == 'I_LKVLY']['Factor'].iloc[0] / (df_factors[df_factors['Location'] == 'I_LKVLY']['Factor'].iloc[0] +
                                                                                                                                 df_factors[df_factors['Location'] == 'I_NNA013']['Factor'].iloc[0])

    df_location = pd.Series(np.where(df_full_data['11426170'].iloc[1:] < 7.99, df_lake_valley_canal, pd.concat([df_lake_valley_canal, df_nf_american], axis=1).max(axis=1)), index=df_nf_american.index)

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_LKVLY'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1922, 2025)), 'I_LKVLY')


def I_NNA013(df_unimpaired_data, df_full_data, df_rim_inflows, df_factors):
    """
    Calculate the final rim inflow for CalSim. Location: I_NNA013

    Parameters
    ----------
    df_unimpaired_data: dataframe
        Dataframe of unimpaired data to pull from
    df_full_data: dataframe
        Dataframe of the gauge data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already
    df_factors: dataframe
        Watershed factors

    Returns
    -------
    None
    """

    df_nf_american = df_unimpaired_data['11427000'] * df_factors[df_factors['Location'] == 'I_NNA013']['Factor'].iloc[0]

    df_nf_american.fillna(df_unimpaired_data['11426500'] * df_factors[df_factors['Location'] == 'I_NNA013']['Factor'].iloc[0] * 1.070, inplace=True)

    df_lake_valley_canal = df_unimpaired_data['11426190'] * df_factors[df_factors['Location'] == 'I_NNA013']['Factor'].iloc[0] / (df_factors[df_factors['Location'] == 'I_LKVLY']['Factor'].iloc[0] +
                                                                                                                                  df_factors[df_factors['Location'] == 'I_NNA013']['Factor'].iloc[0])

    df_location = pd.Series(np.where(df_full_data['11426170'].iloc[1:] < 7.99, df_lake_valley_canal, pd.concat([df_lake_valley_canal, df_nf_american], axis=1).max(axis=1)), index=df_nf_american.index)

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_NNA013'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1922, 2025)), 'I_NNA013')


def I_NFA054(df_unimpaired_data, df_rim_inflows, df_factors):
    """
    Calculate the final rim inflow for CalSim. Location: I_NFA054

    Parameters
    ----------
    df_unimpaired_data: dataframe
        Dataframe of unimpaired data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already
    df_factors: dataframe
        Watershed factors

    Returns
    -------
    None
    """

    df_location = df_unimpaired_data['11427000'] * df_factors[df_factors['Location'] == 'I_NFA054']['Factor'].iloc[0]

    df_location.fillna(df_unimpaired_data['11426500'] * df_factors[df_factors['Location'] == 'I_NFA054']['Factor'].iloc[0] * 1.070, inplace=True)

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_NFA054'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1922, 2025)), 'I_NFA054')


def I_CYN009(df_unimpaired_data, df_rim_inflows, df_factors):
    """
    Calculate the final rim inflow for CalSim. Location: I_CYN009

    Parameters
    ----------
    df_unimpaired_data: dataframe
        Dataframe of unimpaired data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already
    df_factors: dataframe
        Watershed factors

    Returns
    -------
    None
    """

    df_location = df_unimpaired_data['11427000'] * df_factors[df_factors['Location'] == 'I_CYN009']['Factor'].iloc[0]

    df_location.fillna(df_unimpaired_data['11426500'] * df_factors[df_factors['Location'] == 'I_CYN009']['Factor'].iloc[0] * 1.070, inplace=True)

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_CYN009'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1922, 2025)), 'I_CYN009')

def I_NFA022(df_unimpaired_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_NFA022

    Parameters
    ----------
    df_unimpaired_data: dataframe
        Dataframe of unimpaired data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    df_location = df_unimpaired_data['11427000']

    df_location.fillna(df_unimpaired_data['11426500'] * 1.070, inplace=True)

    df_location = df_location - df_rim_inflows['I_NFA054'] - df_rim_inflows['I_NNA013'] - df_rim_inflows['I_LKVLY'] - df_rim_inflows['I_CYN009']

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_NFA022'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1922, 2025)), 'I_NFA022')


def I_NFA016(df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_NFA016

    Parameters
    ----------
    df_unimpaired_data: dataframe
        Dataframe of unimpaired data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
        """

    df_location = df_rim_inflows['I_NFA022'] * 0.070803

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_NFA016'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1922, 2025)), 'I_NFA016')


def I_SFA076(df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_SFA076

    Parameters
    ----------
    df_unimpaired_data: dataframe
        Dataframe of unimpaired data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
        """

    df_location = df_rim_inflows['I_SFA066'] * 0.260 / 0.443

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_SFA076'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1923, 2025)), 'I_SFA076')


def I_SLF009(df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_SLF009

    Parameters
    ----------
    df_unimpaired_data: dataframe
        Dataframe of unimpaired data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
        """

    df_location = df_rim_inflows['I_SFA066'] * 0.297 / 0.443

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_SLF009'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1923, 2025)), 'I_SLF009')


def I_ALD004(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_ALD004

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11440000_B']

    # first year uses A data
    df_location.iloc[:12] = df_extended_data['11440000_A'].iloc[:12]

    # watershed factor
    df_location = df_location * 0.848

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_ALD004'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1923, 1982)), 'I_ALD004')

def I_ALD002(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_ALD002

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11440000_B']

    # first year uses A data
    df_location.iloc[:12] = df_extended_data['11440000_A'].iloc[:12]

    # watershed factor
    df_location = df_location * 0.152

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_ALD002'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1923, 1982)), 'I_ALD002')


def I_PLM001(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_PLM001

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11440500_B']

    # first year uses A data
    df_location.iloc[:12] = df_extended_data['11440500_A'].iloc[:12]

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_PLM001'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1923, 1940)), 'I_PLM001')


def I_UNVLY(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_UNVLY

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11441000']

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_UNVLY'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1925, 1961)) + [1966, 1976, 1977, 1987, 1988, 1991, 1992, 2001, 2014, 2015, 2021], 'I_UNVLY')


def I_ICEHS(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_ICEHS

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11441500']

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_ICEHS'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1925, 2025)), 'I_ICEHS')


def I_SLV006(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_SLV006

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11442000']

    # subtract upstream
    df_location = df_location - df_rim_inflows['I_UNVLY'] - df_rim_inflows['I_ICEHS']

    # redistribute negatives
    df_location = remove_negatives_timeseries(df_location.to_frame('temporary'))['temporary']

    # watershed factors
    df_location = df_location * 0.485 * 0.76

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_SLV006'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1923, 1962)), 'I_SLV006')


def I_SLV015(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_SLV006

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # get the already calculated location
    df_location = df_rim_inflows['I_SLV006']

    # watershed factors
    df_location = df_location * 0.584 / 0.416

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_SLV015'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1923, 1962)), 'I_SLV015')


def I_BSH003(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_BSH003

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # get the already calculated location
    df_location = df_rim_inflows['I_SLV006']

    # watershed factors
    df_location = df_location * 0.24 / 0.76

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_BSH003'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1923, 1962)), 'I_BSH003')


def I_SFA040(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_SFA040

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11443500_D']

    df_location.loc[:datetime(1922, 9, 30)] = df_extended_data['11443500_A'].loc[:datetime(1922, 9, 30)]

    # subtract upstream
    df_location = (df_location - df_rim_inflows['I_PYR001'] - df_rim_inflows['I_ALOHA'] - df_rim_inflows['I_SFA076'] - df_rim_inflows['I_CAPLS'] - df_rim_inflows['I_SILVR']
                   - df_rim_inflows['I_SLF009'] - df_rim_inflows['I_SFA066'] - df_rim_inflows['I_ALD004'] - df_rim_inflows['I_ALD002'] - df_rim_inflows['I_PLM001']
                   - df_rim_inflows['I_UNVLY'] - df_rim_inflows['I_ICEHS'] - df_rim_inflows['I_SLV015'] - df_rim_inflows['I_SLV006'] - df_rim_inflows['I_BSH003'])

    # redistribute negatives
    df_location_positive = remove_negatives_timeseries(df_location.to_frame('temporary'))['temporary']

    # splits which years use the redistributed negatives
    df_location.loc[:datetime(1922, 9, 30)] = df_location_positive.loc[:datetime(1922, 9, 30)]
    df_location.loc[datetime(1967,10, 31): datetime(1973, 9, 30)] = df_location_positive.loc[datetime(1967,10, 31): datetime(1973, 9, 30)]

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_SFA040'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1923, 1968)) + list(range(1974, 2025)), 'I_SFA040')


def I_RCK001(df_extended_data, df_rim_inflows):
    """
        Calculate the final rim inflow for CalSim. Location: I_RCK001

        Parameters
        ----------
        df_extended_data: dataframe
            Dataframe of extended (and unimpaired where relevant) data to pull from
        df_rim_inflows: dataframe
            Dataframe of rim inflows that have been calculated already

        Returns
        -------
        None
        """

    # pull out the relevant station
    df_location = df_extended_data['11444201']

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_RCK001'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1987, 2009)) + [2010, 2012, 2013, 2017], 'I_RCK001')


def I_SFA030(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_SFA030

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = (df_extended_data['11444500'] - df_rim_inflows['I_PLM001'] - df_rim_inflows['I_ALD002'] - df_rim_inflows['I_UNVLY'] - df_rim_inflows['I_ICEHS'] - df_rim_inflows['I_SFA066']
                   - df_rim_inflows['I_CAPLS'] - df_rim_inflows['I_SILVR'] - df_rim_inflows['I_SLV015'] - df_rim_inflows['I_SLV006'] - df_rim_inflows['I_ALOHA'] - df_rim_inflows['I_PYR001']
                   - df_rim_inflows['I_BSH003'] - df_rim_inflows['I_SFA040'] - df_rim_inflows['I_RCK001'] - df_rim_inflows['I_SFA076'] - df_rim_inflows['I_SLF009'] - df_rim_inflows['I_ALD004']
                   )

    # redistribute negatives
    df_location_positive = remove_negatives_timeseries(df_location.to_frame('temporary'))['temporary']

    # the synthetic years used the redistributed negatives
    df_location.loc[:datetime(1964, 9, 30)] = df_location_positive.loc[:datetime(1964, 9, 30)]

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_SFA030'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1965, 2025)), 'I_SFA030')


def I_WBR001(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_WBR001

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out the relevant station
    df_location = df_extended_data['11446000']

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_WBR001'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1944, 1960)), 'I_WBR001')


def I_FOLSM(df_full_data, df_unimpaired_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_FOLSM

    Parameters
    ----------
    df_full_data: dataframe
        Dataframe of the gauge data to pull from
    df_unimpaired_data: dataframe
        Dataframe of unimpaired flows
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    df_location = df_unimpaired_data['CalSim3'] - df_rim_inflows[['I_NNA013', 'I_NFA054','I_LKVLY', 'I_NFA022',  'I_CYN009', 'I_FRMDW','I_RUB002', 'I_STMPY', 'I_PLC007', 'I_SLC003', 'I_LNG012',
                                                            'I_NLC003',  'I_SFR006', 'I_GERLE','I_LOONL', 'I_LRB004', 'I_HHOLE', 'I_RUB047','I_NMA003', 'I_MFA036', 'I_DCC010', 'I_MFA025', 'I_MFA023',
                                                            'I_PLM001',  'I_ALD004', 'I_ALD002', 'I_UNVLY', 'I_ICEHS','I_SFA066','I_SLF009', 'I_SFA076', 'I_CAPLS', 'I_SILVR', 'I_SFA040', 'I_SFA030',
                                                            'I_MFA001', 'I_SLV015', 'I_SLV006', 'I_ALOHA', 'I_BSH003', 'I_PYR001', 'I_RCK001', 'I_WBR001', 'I_NFA016']].sum(axis=1)

    # subtract out this flow
    df_location = df_location - df_full_data['Folsom Fair Oaks']

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_FOLSM'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, list(range(1922, 2025)), 'I_FOLSM')


def I_ECHOL(df_extended_data, df_rim_inflows):
    """
    Calculate the final rim inflow for CalSim. Location: I_ECHOL

    Parameters
    ----------
    df_extended_data: dataframe
        Dataframe of extended (and unimpaired where relevant) data to pull from
    df_rim_inflows: dataframe
        Dataframe of rim inflows that have been calculated already

    Returns
    -------
    None
    """

    # pull out Caples
    df_location = df_rim_inflows['I_CAPLS'] * 0.385 + 0.311

    # set anything negative to zero
    df_location.loc[df_location < 0] = 0

    # round to two decimal places
    df_location = df_location.round(2)

    # add into the rim inflow dataframe
    df_rim_inflows['I_ECHOL'] = df_location

    # create the plots to compare the observed vs synthetic data
    create_final_flow_plots(df_location, [], 'I_ECHOL')

######################################################
#### Region : "Sacramento Other"                   ###
######################################################


def I_EPARK(df_extended_data, df_rim_inflows):
 
    df_location = df_extended_data['Epark']
    df_location = remove_negatives_timeseries(df_location.to_frame('temporary'))['temporary']
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_EPARK'] = df_location
    create_final_flow_plots(df_location, list(range(1922, 2021)), 'I_EPARK')

def I_SGRGE(df_extended_data, df_rim_inflows):

    df_location = df_extended_data['SGRGE_IN']
    df_location = remove_negatives_timeseries(df_location.to_frame('temporary'))['temporary']
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_SGRGE'] = df_location
    create_final_flow_plots(df_location, list(range(1922, 2021)), 'I_SGRGE')
       
def I_ANT011(df_extended_data, df_rim_inflows):

    df_location = df_extended_data['11379000']
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_ANT011'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_ANT011')

def I_MLC006(df_extended_data, df_rim_inflows):

    df_location = df_extended_data['11381500']
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_MLC006'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_MLC006')

def I_DRC012(df_extended_data, df_rim_inflows):

    df_location = df_extended_data['11383500']
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_DRC012'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_DRC012')

def I_SHSTA(df_extended_data, df_rim_inflows):

    df_location = df_extended_data['SHA']
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_SHSTA'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_SHSTA')

def I_COW014 (df_extended_data, df_rim_inflows):

    df_location = df_extended_data['11374000'] * 0.915    ####  account for differences in drainage area at the gauge location (USGS 11374000) and at the outflow point for the upstream rim watershed.
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_COW014'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_COW014')

def I_BTL006 (df_extended_data, df_rim_inflows):

    df_location = df_extended_data['11376550']   ####  account for differences in drainage area at the gauge location (USGS 11374000) and at the outflow point for the upstream rim watershed.
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_BTL006'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_BTL006')
    
def I_PYN001 (df_extended_data, df_rim_inflows):
    df_location = df_extended_data['11377500'] * 1.1    ####  account for differences in drainage area at the gauge location (USGS 11377500) and at the outflow point for the upstream rim watershed.
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_PYN001'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_PYN001')
    
    
def I_ELD027 (df_extended_data, df_rim_inflows):

    df_location = df_extended_data['11379500']  ####  
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_ELD027'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_ELD027')
    
def I_MNS000 (df_extended_data, df_rim_inflows):

    df_location = df_extended_data['11379000'] * 2.359  ####  
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_MNS000'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_MNS000')
    
def I_TRNTY (df_extended_data, df_rim_inflows):

    df_location = df_extended_data['11525500'] ####  
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_TRNTY'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_TRNTY')
    
def I_THM028 (df_extended_data, df_rim_inflows):

    df_location = df_extended_data['11382000'] ####  
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_THM028'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_THM028')
    
def I_CLR011 (df_extended_data, df_rim_inflows):

    df_location = df_extended_data['WKYTN'] * 0.14 ####
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_CLR011'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_CLR011')
    
def I_WKYTN (df_extended_data, df_rim_inflows):

    df_location = df_extended_data['11372000'] * 0.86 ####
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_WKYTN'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_WKYTN')
    
def I_LWSTN (df_extended_data, df_rim_inflows):

    df_location = df_extended_data["LWSTN"]  ####
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_LWSTN'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_LWSTN')
    
def I_BCC014 (df_extended_data, df_rim_inflows):

    df_location = df_extended_data["11384000"]  ####
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_BCC014'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_BCC014')
    
def I_BTC048 (df_extended_data, df_rim_inflows):

    df_location = df_extended_data["11390000"]  ####
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_BTC048'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_BTC048')
    
def I_LCC038 (df_extended_data, df_rim_inflows):

    df_location = df_extended_data["A04280"]  ####
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_LCC038'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_LCC038')
    
def I_CLRLK (df_extended_data, df_rim_inflows):

    df_location = df_extended_data["11451000"]  ####
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_CLRLK'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_CLRLK')
    
def I_PTH070 (df_extended_data, df_rim_inflows):

    df_location = df_extended_data["11454000"]  ####
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_PTH070'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_PTH070')
    
def I_BRC003 (df_extended_data, df_rim_inflows):

    df_location = df_extended_data["11451715"]  ####
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_BRC003'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_BRC003')
    
def I_CCH053 (df_extended_data, df_rim_inflows):

    df_location = df_extended_data["11451760"] * 0.959545455   ####
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_CCH053'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_CCH053')
    
def I_LDC029(df_rim_inflows):

    df_location = df_rim_inflows['I_LCC038'] * (1.3155 * 0.8937)
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_LDC029'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2025)), 'I_LDC029')     #BLKBT
    
   
def I_BLKBT (df_extended_data, df_rim_inflows):

    df_location = df_extended_data["BLKBT_neg"]  ####
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_BLKBT'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2021)), 'I_BLKBT')    
    
def I_INDVL(df_extended_data, df_rim_inflows):

    df_location = df_extended_data['11451300']
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_INDVL'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2021)), 'I_INDVL')    
    
def I_BCN010(df_extended_data, df_rim_inflows):

    df_location = df_extended_data['11374100']
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_BCN010'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2021)), 'I_BCN010')


def I_CWD018(df_extended_data, df_rim_inflows):

    df_location = df_extended_data['11375810']
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_CWD018'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 1986)), 'I_CWD018')

def I_SCW008(df_extended_data, df_rim_inflows):

    df_location = df_extended_data['11375870']
    df_location.loc[df_location < 0] = 0
    df_location = df_location.round(2)
    df_rim_inflows['I_SCW008'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 1986)), 'I_SCW008')

def I_HON021(df_extended_data, df_rim_inflows):

    df_location = df_extended_data['11407500']
    #df_location.loc[df_location < 0] = 0
    #df_location = df_location.round(2)   # skip as not applied in excel sheet
    df_rim_inflows['I_HON021'] = df_location
    create_final_flow_plots(df_location, list(range(1964, 2021)), 'I_HON021') 