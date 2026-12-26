"""
TestQTimeZone asks each function of QTimeZone what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QByteArrayView, QDate, QDateTime
from cutienator.QtCore import QList, QLocale, QTime, QTimeZone, Qt

from tests.charon_test import CharonTest


class TestQTimeZone(CharonTest):
  """The functions of QTimeZone."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTimeZone(QTimeZone.Initialization.UTC)
    self.other = QTimeZone.fromSecondsAheadOfUtc(3600)
    self.empty = QTimeZone()

  def test_from_duration_ahead_of_utc(self) -> None:
    """What 'fromDurationAheadOfUtc' answers."""
    #  QTimeZone QTimeZone::fromDurationAheadOfUtc(std::chrono::seconds
    #      offset)
    self.assertAnswer(
        QTimeZone.fromDurationAheadOfUtc(2),
        QTimeZone.fromSecondsAheadOfUtc(2))
    self.assertAnswer(
        QTimeZone.fromDurationAheadOfUtc(3),
        QTimeZone.fromSecondsAheadOfUtc(3))

  def test_from_seconds_ahead_of_utc(self) -> None:
    """What 'fromSecondsAheadOfUtc' answers."""
    #  QTimeZone QTimeZone::fromSecondsAheadOfUtc(int offset)
    self.assertAnswer(
        QTimeZone.fromSecondsAheadOfUtc(2),
        QTimeZone.fromSecondsAheadOfUtc(2))
    self.assertAnswer(
        QTimeZone.fromSecondsAheadOfUtc(3),
        QTimeZone.fromSecondsAheadOfUtc(3))

  def test_is_utc_or_fixed_offset(self) -> None:
    """What 'isUtcOrFixedOffset' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QTimeZone::isUtcOrFixedOffset(Qt::TimeSpec spec)
    self.assertAnswer(QTimeZone.isUtcOrFixedOffset(Qt.TimeSpec.UTC), True)
    self.assertAnswer(
        QTimeZone.isUtcOrFixedOffset(Qt.TimeSpec.TimeZone), False)
    self.assertAnswer(
        QTimeZone.isUtcOrFixedOffset(Qt.TimeSpec.OffsetFromUTC), True)
    self.assertAnswer(QTimeZone.isUtcOrFixedOffset(Qt.TimeSpec.UTC), True)
    #  bool QTimeZone::isUtcOrFixedOffset() const
    self.assertAnswer(one.isUtcOrFixedOffset(), True)
    self.assertAnswer(other.isUtcOrFixedOffset(), True)
    self.assertAnswer(empty.isUtcOrFixedOffset(), False)

  def test_utc(self) -> None:
    """What 'utc' answers."""
    #  QTimeZone QTimeZone::utc()
    self.assertAnswer(QTimeZone.utc(), QTimeZone(QByteArray(b'UTC')))

  def test_is_time_zone_id_available(self) -> None:
    """What 'isTimeZoneIdAvailable' answers."""
    #  bool QTimeZone::isTimeZoneIdAvailable(QByteArrayView ianaId)
    self.assertAnswer(
        QTimeZone.isTimeZoneIdAvailable(QByteArrayView(b'Hello World')),
        False)
    self.assertAnswer(
        QTimeZone.isTimeZoneIdAvailable(QByteArrayView(b'abcdefgh')), False)
    self.assertAnswer(
        QTimeZone.isTimeZoneIdAvailable(QByteArrayView(b'x=1; y=2')), False)
    self.assertAnswer(
        QTimeZone.isTimeZoneIdAvailable(QByteArrayView(b'Hello World')),
        False)

  def test_available_time_zone_ids(self) -> None:
    """What 'availableTimeZoneIds' answers."""
    #  QList<QByteArray> QTimeZone::availableTimeZoneIds()
    self.assertAnswer(
        QTimeZone.availableTimeZoneIds(),
        QList[QByteArray](
            [
                QByteArray(b'Africa/Abidjan'),
                QByteArray(b'Africa/Accra'),
                QByteArray(b'Africa/Addis_Ababa'),
                QByteArray(b'Africa/Algiers'),
                QByteArray(b'Africa/Asmara'),
                QByteArray(b'Africa/Asmera'),
                QByteArray(b'Africa/Bamako'),
                QByteArray(b'Africa/Bangui'),
                QByteArray(b'Africa/Banjul'),
                QByteArray(b'Africa/Bissau'),
                QByteArray(b'Africa/Blantyre'),
                QByteArray(b'Africa/Brazzaville'),
                QByteArray(b'Africa/Bujumbura'),
                QByteArray(b'Africa/Cairo'),
                QByteArray(b'Africa/Casablanca'),
                QByteArray(b'Africa/Ceuta'),
                QByteArray(b'Africa/Conakry'),
                QByteArray(b'Africa/Dakar'),
                QByteArray(b'Africa/Dar_es_Salaam'),
                QByteArray(b'Africa/Djibouti'),
                QByteArray(b'Africa/Douala'),
                QByteArray(b'Africa/El_Aaiun'),
                QByteArray(b'Africa/Freetown'),
                QByteArray(b'Africa/Gaborone'),
                QByteArray(b'Africa/Harare'),
                QByteArray(b'Africa/Johannesburg'),
                QByteArray(b'Africa/Juba'),
                QByteArray(b'Africa/Kampala'),
                QByteArray(b'Africa/Khartoum'),
                QByteArray(b'Africa/Kigali'),
                QByteArray(b'Africa/Kinshasa'),
                QByteArray(b'Africa/Lagos'),
                QByteArray(b'Africa/Libreville'),
                QByteArray(b'Africa/Lome'),
                QByteArray(b'Africa/Luanda'),
                QByteArray(b'Africa/Lubumbashi'),
                QByteArray(b'Africa/Lusaka'),
                QByteArray(b'Africa/Malabo'),
                QByteArray(b'Africa/Maputo'),
                QByteArray(b'Africa/Maseru'),
                QByteArray(b'Africa/Mbabane'),
                QByteArray(b'Africa/Mogadishu'),
                QByteArray(b'Africa/Monrovia'),
                QByteArray(b'Africa/Nairobi'),
                QByteArray(b'Africa/Ndjamena'),
                QByteArray(b'Africa/Niamey'),
                QByteArray(b'Africa/Nouakchott'),
                QByteArray(b'Africa/Ouagadougou'),
                QByteArray(b'Africa/Porto-Novo'),
                QByteArray(b'Africa/Sao_Tome'),
                QByteArray(b'Africa/Timbuktu'),
                QByteArray(b'Africa/Tripoli'),
                QByteArray(b'Africa/Tunis'),
                QByteArray(b'Africa/Windhoek'),
                QByteArray(b'America/Adak'),
                QByteArray(b'America/Anchorage'),
                QByteArray(b'America/Anguilla'),
                QByteArray(b'America/Antigua'),
                QByteArray(b'America/Araguaina'),
                QByteArray(b'America/Argentina/Buenos_Aires'),
                QByteArray(b'America/Argentina/Catamarca'),
                QByteArray(b'America/Argentina/ComodRivadavia'),
                QByteArray(b'America/Argentina/Cordoba'),
                QByteArray(b'America/Argentina/Jujuy'),
                QByteArray(b'America/Argentina/La_Rioja'),
                QByteArray(b'America/Argentina/Mendoza'),
                QByteArray(b'America/Argentina/Rio_Gallegos'),
                QByteArray(b'America/Argentina/Salta'),
                QByteArray(b'America/Argentina/San_Juan'),
                QByteArray(b'America/Argentina/San_Luis'),
                QByteArray(b'America/Argentina/Tucuman'),
                QByteArray(b'America/Argentina/Ushuaia'),
                QByteArray(b'America/Aruba'),
                QByteArray(b'America/Asuncion'),
                QByteArray(b'America/Atikokan'),
                QByteArray(b'America/Atka'),
                QByteArray(b'America/Bahia'),
                QByteArray(b'America/Bahia_Banderas'),
                QByteArray(b'America/Barbados'),
                QByteArray(b'America/Belem'),
                QByteArray(b'America/Belize'),
                QByteArray(b'America/Blanc-Sablon'),
                QByteArray(b'America/Boa_Vista'),
                QByteArray(b'America/Bogota'),
                QByteArray(b'America/Boise'),
                QByteArray(b'America/Buenos_Aires'),
                QByteArray(b'America/Cambridge_Bay'),
                QByteArray(b'America/Campo_Grande'),
                QByteArray(b'America/Cancun'),
                QByteArray(b'America/Caracas'),
                QByteArray(b'America/Catamarca'),
                QByteArray(b'America/Cayenne'),
                QByteArray(b'America/Cayman'),
                QByteArray(b'America/Chicago'),
                QByteArray(b'America/Chihuahua'),
                QByteArray(b'America/Ciudad_Juarez'),
                QByteArray(b'America/Coral_Harbour'),
                QByteArray(b'America/Cordoba'),
                QByteArray(b'America/Costa_Rica'),
                QByteArray(b'America/Coyhaique'),
                QByteArray(b'America/Creston'),
                QByteArray(b'America/Cuiaba'),
                QByteArray(b'America/Curacao'),
                QByteArray(b'America/Danmarkshavn'),
                QByteArray(b'America/Dawson'),
                QByteArray(b'America/Dawson_Creek'),
                QByteArray(b'America/Denver'),
                QByteArray(b'America/Detroit'),
                QByteArray(b'America/Dominica'),
                QByteArray(b'America/Edmonton'),
                QByteArray(b'America/Eirunepe'),
                QByteArray(b'America/El_Salvador'),
                QByteArray(b'America/Ensenada'),
                QByteArray(b'America/Fort_Nelson'),
                QByteArray(b'America/Fort_Wayne'),
                QByteArray(b'America/Fortaleza'),
                QByteArray(b'America/Glace_Bay'),
                QByteArray(b'America/Godthab'),
                QByteArray(b'America/Goose_Bay'),
                QByteArray(b'America/Grand_Turk'),
                QByteArray(b'America/Grenada'),
                QByteArray(b'America/Guadeloupe'),
                QByteArray(b'America/Guatemala'),
                QByteArray(b'America/Guayaquil'),
                QByteArray(b'America/Guyana'),
                QByteArray(b'America/Halifax'),
                QByteArray(b'America/Havana'),
                QByteArray(b'America/Hermosillo'),
                QByteArray(b'America/Indiana/Indianapolis'),
                QByteArray(b'America/Indiana/Knox'),
                QByteArray(b'America/Indiana/Marengo'),
                QByteArray(b'America/Indiana/Petersburg'),
                QByteArray(b'America/Indiana/Tell_City'),
                QByteArray(b'America/Indiana/Vevay'),
                QByteArray(b'America/Indiana/Vincennes'),
                QByteArray(b'America/Indiana/Winamac'),
                QByteArray(b'America/Indianapolis'),
                QByteArray(b'America/Inuvik'),
                QByteArray(b'America/Iqaluit'),
                QByteArray(b'America/Jamaica'),
                QByteArray(b'America/Jujuy'),
                QByteArray(b'America/Juneau'),
                QByteArray(b'America/Kentucky/Louisville'),
                QByteArray(b'America/Kentucky/Monticello'),
                QByteArray(b'America/Knox_IN'),
                QByteArray(b'America/Kralendijk'),
                QByteArray(b'America/La_Paz'),
                QByteArray(b'America/Lima'),
                QByteArray(b'America/Los_Angeles'),
                QByteArray(b'America/Louisville'),
                QByteArray(b'America/Lower_Princes'),
                QByteArray(b'America/Maceio'),
                QByteArray(b'America/Managua'),
                QByteArray(b'America/Manaus'),
                QByteArray(b'America/Marigot'),
                QByteArray(b'America/Martinique'),
                QByteArray(b'America/Matamoros'),
                QByteArray(b'America/Mazatlan'),
                QByteArray(b'America/Mendoza'),
                QByteArray(b'America/Menominee'),
                QByteArray(b'America/Merida'),
                QByteArray(b'America/Metlakatla'),
                QByteArray(b'America/Mexico_City'),
                QByteArray(b'America/Miquelon'),
                QByteArray(b'America/Moncton'),
                QByteArray(b'America/Monterrey'),
                QByteArray(b'America/Montevideo'),
                QByteArray(b'America/Montreal'),
                QByteArray(b'America/Montserrat'),
                QByteArray(b'America/Nassau'),
                QByteArray(b'America/New_York'),
                QByteArray(b'America/Nipigon'),
                QByteArray(b'America/Nome'),
                QByteArray(b'America/Noronha'),
                QByteArray(b'America/North_Dakota/Beulah'),
                QByteArray(b'America/North_Dakota/Center'),
                QByteArray(b'America/North_Dakota/New_Salem'),
                QByteArray(b'America/Nuuk'),
                QByteArray(b'America/Ojinaga'),
                QByteArray(b'America/Panama'),
                QByteArray(b'America/Pangnirtung'),
                QByteArray(b'America/Paramaribo'),
                QByteArray(b'America/Phoenix'),
                QByteArray(b'America/Port-au-Prince'),
                QByteArray(b'America/Port_of_Spain'),
                QByteArray(b'America/Porto_Acre'),
                QByteArray(b'America/Porto_Velho'),
                QByteArray(b'America/Puerto_Rico'),
                QByteArray(b'America/Punta_Arenas'),
                QByteArray(b'America/Rainy_River'),
                QByteArray(b'America/Rankin_Inlet'),
                QByteArray(b'America/Recife'),
                QByteArray(b'America/Regina'),
                QByteArray(b'America/Resolute'),
                QByteArray(b'America/Rio_Branco'),
                QByteArray(b'America/Rosario'),
                QByteArray(b'America/Santa_Isabel'),
                QByteArray(b'America/Santarem'),
                QByteArray(b'America/Santiago'),
                QByteArray(b'America/Santo_Domingo'),
                QByteArray(b'America/Sao_Paulo'),
                QByteArray(b'America/Scoresbysund'),
                QByteArray(b'America/Shiprock'),
                QByteArray(b'America/Sitka'),
                QByteArray(b'America/St_Barthelemy'),
                QByteArray(b'America/St_Johns'),
                QByteArray(b'America/St_Kitts'),
                QByteArray(b'America/St_Lucia'),
                QByteArray(b'America/St_Thomas'),
                QByteArray(b'America/St_Vincent'),
                QByteArray(b'America/Swift_Current'),
                QByteArray(b'America/Tegucigalpa'),
                QByteArray(b'America/Thule'),
                QByteArray(b'America/Thunder_Bay'),
                QByteArray(b'America/Tijuana'),
                QByteArray(b'America/Toronto'),
                QByteArray(b'America/Tortola'),
                QByteArray(b'America/Vancouver'),
                QByteArray(b'America/Virgin'),
                QByteArray(b'America/Whitehorse'),
                QByteArray(b'America/Winnipeg'),
                QByteArray(b'America/Yakutat'),
                QByteArray(b'America/Yellowknife'),
                QByteArray(b'Antarctica/Casey'),
                QByteArray(b'Antarctica/Davis'),
                QByteArray(b'Antarctica/DumontDUrville'),
                QByteArray(b'Antarctica/Macquarie'),
                QByteArray(b'Antarctica/Mawson'),
                QByteArray(b'Antarctica/McMurdo'),
                QByteArray(b'Antarctica/Palmer'),
                QByteArray(b'Antarctica/Rothera'),
                QByteArray(b'Antarctica/South_Pole'),
                QByteArray(b'Antarctica/Syowa'),
                QByteArray(b'Antarctica/Troll'),
                QByteArray(b'Antarctica/Vostok'),
                QByteArray(b'Arctic/Longyearbyen'),
                QByteArray(b'Asia/Aden'),
                QByteArray(b'Asia/Almaty'),
                QByteArray(b'Asia/Amman'),
                QByteArray(b'Asia/Anadyr'),
                QByteArray(b'Asia/Aqtau'),
                QByteArray(b'Asia/Aqtobe'),
                QByteArray(b'Asia/Ashgabat'),
                QByteArray(b'Asia/Ashkhabad'),
                QByteArray(b'Asia/Atyrau'),
                QByteArray(b'Asia/Baghdad'),
                QByteArray(b'Asia/Bahrain'),
                QByteArray(b'Asia/Baku'),
                QByteArray(b'Asia/Bangkok'),
                QByteArray(b'Asia/Barnaul'),
                QByteArray(b'Asia/Beirut'),
                QByteArray(b'Asia/Bishkek'),
                QByteArray(b'Asia/Brunei'),
                QByteArray(b'Asia/Calcutta'),
                QByteArray(b'Asia/Chita'),
                QByteArray(b'Asia/Choibalsan'),
                QByteArray(b'Asia/Chongqing'),
                QByteArray(b'Asia/Chungking'),
                QByteArray(b'Asia/Colombo'),
                QByteArray(b'Asia/Dacca'),
                QByteArray(b'Asia/Damascus'),
                QByteArray(b'Asia/Dhaka'),
                QByteArray(b'Asia/Dili'),
                QByteArray(b'Asia/Dubai'),
                QByteArray(b'Asia/Dushanbe'),
                QByteArray(b'Asia/Famagusta'),
                QByteArray(b'Asia/Gaza'),
                QByteArray(b'Asia/Harbin'),
                QByteArray(b'Asia/Hebron'),
                QByteArray(b'Asia/Ho_Chi_Minh'),
                QByteArray(b'Asia/Hong_Kong'),
                QByteArray(b'Asia/Hovd'),
                QByteArray(b'Asia/Irkutsk'),
                QByteArray(b'Asia/Istanbul'),
                QByteArray(b'Asia/Jakarta'),
                QByteArray(b'Asia/Jayapura'),
                QByteArray(b'Asia/Jerusalem'),
                QByteArray(b'Asia/Kabul'),
                QByteArray(b'Asia/Kamchatka'),
                QByteArray(b'Asia/Karachi'),
                QByteArray(b'Asia/Kashgar'),
                QByteArray(b'Asia/Kathmandu'),
                QByteArray(b'Asia/Katmandu'),
                QByteArray(b'Asia/Khandyga'),
                QByteArray(b'Asia/Kolkata'),
                QByteArray(b'Asia/Krasnoyarsk'),
                QByteArray(b'Asia/Kuala_Lumpur'),
                QByteArray(b'Asia/Kuching'),
                QByteArray(b'Asia/Kuwait'),
                QByteArray(b'Asia/Macao'),
                QByteArray(b'Asia/Macau'),
                QByteArray(b'Asia/Magadan'),
                QByteArray(b'Asia/Makassar'),
                QByteArray(b'Asia/Manila'),
                QByteArray(b'Asia/Muscat'),
                QByteArray(b'Asia/Nicosia'),
                QByteArray(b'Asia/Novokuznetsk'),
                QByteArray(b'Asia/Novosibirsk'),
                QByteArray(b'Asia/Omsk'),
                QByteArray(b'Asia/Oral'),
                QByteArray(b'Asia/Phnom_Penh'),
                QByteArray(b'Asia/Pontianak'),
                QByteArray(b'Asia/Pyongyang'),
                QByteArray(b'Asia/Qatar'),
                QByteArray(b'Asia/Qostanay'),
                QByteArray(b'Asia/Qyzylorda'),
                QByteArray(b'Asia/Rangoon'),
                QByteArray(b'Asia/Riyadh'),
                QByteArray(b'Asia/Saigon'),
                QByteArray(b'Asia/Sakhalin'),
                QByteArray(b'Asia/Samarkand'),
                QByteArray(b'Asia/Seoul'),
                QByteArray(b'Asia/Shanghai'),
                QByteArray(b'Asia/Singapore'),
                QByteArray(b'Asia/Srednekolymsk'),
                QByteArray(b'Asia/Taipei'),
                QByteArray(b'Asia/Tashkent'),
                QByteArray(b'Asia/Tbilisi'),
                QByteArray(b'Asia/Tehran'),
                QByteArray(b'Asia/Tel_Aviv'),
                QByteArray(b'Asia/Thimbu'),
                QByteArray(b'Asia/Thimphu'),
                QByteArray(b'Asia/Tokyo'),
                QByteArray(b'Asia/Tomsk'),
                QByteArray(b'Asia/Ujung_Pandang'),
                QByteArray(b'Asia/Ulaanbaatar'),
                QByteArray(b'Asia/Ulan_Bator'),
                QByteArray(b'Asia/Urumqi'),
                QByteArray(b'Asia/Ust-Nera'),
                QByteArray(b'Asia/Vientiane'),
                QByteArray(b'Asia/Vladivostok'),
                QByteArray(b'Asia/Yakutsk'),
                QByteArray(b'Asia/Yangon'),
                QByteArray(b'Asia/Yekaterinburg'),
                QByteArray(b'Asia/Yerevan'),
                QByteArray(b'Atlantic/Azores'),
                QByteArray(b'Atlantic/Bermuda'),
                QByteArray(b'Atlantic/Canary'),
                QByteArray(b'Atlantic/Cape_Verde'),
                QByteArray(b'Atlantic/Faeroe'),
                QByteArray(b'Atlantic/Faroe'),
                QByteArray(b'Atlantic/Jan_Mayen'),
                QByteArray(b'Atlantic/Madeira'),
                QByteArray(b'Atlantic/Reykjavik'),
                QByteArray(b'Atlantic/South_Georgia'),
                QByteArray(b'Atlantic/St_Helena'),
                QByteArray(b'Atlantic/Stanley'),
                QByteArray(b'Australia/ACT'),
                QByteArray(b'Australia/Adelaide'),
                QByteArray(b'Australia/Brisbane'),
                QByteArray(b'Australia/Broken_Hill'),
                QByteArray(b'Australia/Canberra'),
                QByteArray(b'Australia/Currie'),
                QByteArray(b'Australia/Darwin'),
                QByteArray(b'Australia/Eucla'),
                QByteArray(b'Australia/Hobart'),
                QByteArray(b'Australia/LHI'),
                QByteArray(b'Australia/Lindeman'),
                QByteArray(b'Australia/Lord_Howe'),
                QByteArray(b'Australia/Melbourne'),
                QByteArray(b'Australia/NSW'),
                QByteArray(b'Australia/North'),
                QByteArray(b'Australia/Perth'),
                QByteArray(b'Australia/Queensland'),
                QByteArray(b'Australia/South'),
                QByteArray(b'Australia/Sydney'),
                QByteArray(b'Australia/Tasmania'),
                QByteArray(b'Australia/Victoria'),
                QByteArray(b'Australia/West'),
                QByteArray(b'Australia/Yancowinna'),
                QByteArray(b'Brazil/Acre'),
                QByteArray(b'Brazil/DeNoronha'),
                QByteArray(b'Brazil/East'),
                QByteArray(b'Brazil/West'),
                QByteArray(b'CET'),
                QByteArray(b'CST6CDT'),
                QByteArray(b'Canada/Atlantic'),
                QByteArray(b'Canada/Central'),
                QByteArray(b'Canada/Eastern'),
                QByteArray(b'Canada/Mountain'),
                QByteArray(b'Canada/Newfoundland'),
                QByteArray(b'Canada/Pacific'),
                QByteArray(b'Canada/Saskatchewan'),
                QByteArray(b'Canada/Yukon'),
                QByteArray(b'Chile/Continental'),
                QByteArray(b'Chile/EasterIsland'),
                QByteArray(b'Cuba'),
                QByteArray(b'EET'),
                QByteArray(b'EST'),
                QByteArray(b'EST5EDT'),
                QByteArray(b'Egypt'),
                QByteArray(b'Eire'),
                QByteArray(b'Etc/GMT'),
                QByteArray(b'Etc/GMT+0'),
                QByteArray(b'Etc/GMT+1'),
                QByteArray(b'Etc/GMT+10'),
                QByteArray(b'Etc/GMT+11'),
                QByteArray(b'Etc/GMT+12'),
                QByteArray(b'Etc/GMT+2'),
                QByteArray(b'Etc/GMT+3'),
                QByteArray(b'Etc/GMT+4'),
                QByteArray(b'Etc/GMT+5'),
                QByteArray(b'Etc/GMT+6'),
                QByteArray(b'Etc/GMT+7'),
                QByteArray(b'Etc/GMT+8'),
                QByteArray(b'Etc/GMT+9'),
                QByteArray(b'Etc/GMT-0'),
                QByteArray(b'Etc/GMT-1'),
                QByteArray(b'Etc/GMT-10'),
                QByteArray(b'Etc/GMT-11'),
                QByteArray(b'Etc/GMT-12'),
                QByteArray(b'Etc/GMT-13'),
                QByteArray(b'Etc/GMT-14'),
                QByteArray(b'Etc/GMT-2'),
                QByteArray(b'Etc/GMT-3'),
                QByteArray(b'Etc/GMT-4'),
                QByteArray(b'Etc/GMT-5'),
                QByteArray(b'Etc/GMT-6'),
                QByteArray(b'Etc/GMT-7'),
                QByteArray(b'Etc/GMT-8'),
                QByteArray(b'Etc/GMT-9'),
                QByteArray(b'Etc/GMT0'),
                QByteArray(b'Etc/Greenwich'),
                QByteArray(b'Etc/UCT'),
                QByteArray(b'Etc/UTC'),
                QByteArray(b'Etc/Universal'),
                QByteArray(b'Etc/Unknown'),
                QByteArray(b'Etc/Zulu'),
                QByteArray(b'Europe/Amsterdam'),
                QByteArray(b'Europe/Andorra'),
                QByteArray(b'Europe/Astrakhan'),
                QByteArray(b'Europe/Athens'),
                QByteArray(b'Europe/Belfast'),
                QByteArray(b'Europe/Belgrade'),
                QByteArray(b'Europe/Berlin'),
                QByteArray(b'Europe/Bratislava'),
                QByteArray(b'Europe/Brussels'),
                QByteArray(b'Europe/Bucharest'),
                QByteArray(b'Europe/Budapest'),
                QByteArray(b'Europe/Busingen'),
                QByteArray(b'Europe/Chisinau'),
                QByteArray(b'Europe/Copenhagen'),
                QByteArray(b'Europe/Dublin'),
                QByteArray(b'Europe/Gibraltar'),
                QByteArray(b'Europe/Guernsey'),
                QByteArray(b'Europe/Helsinki'),
                QByteArray(b'Europe/Isle_of_Man'),
                QByteArray(b'Europe/Istanbul'),
                QByteArray(b'Europe/Jersey'),
                QByteArray(b'Europe/Kaliningrad'),
                QByteArray(b'Europe/Kiev'),
                QByteArray(b'Europe/Kirov'),
                QByteArray(b'Europe/Kyiv'),
                QByteArray(b'Europe/Lisbon'),
                QByteArray(b'Europe/Ljubljana'),
                QByteArray(b'Europe/London'),
                QByteArray(b'Europe/Luxembourg'),
                QByteArray(b'Europe/Madrid'),
                QByteArray(b'Europe/Malta'),
                QByteArray(b'Europe/Mariehamn'),
                QByteArray(b'Europe/Minsk'),
                QByteArray(b'Europe/Monaco'),
                QByteArray(b'Europe/Moscow'),
                QByteArray(b'Europe/Nicosia'),
                QByteArray(b'Europe/Oslo'),
                QByteArray(b'Europe/Paris'),
                QByteArray(b'Europe/Podgorica'),
                QByteArray(b'Europe/Prague'),
                QByteArray(b'Europe/Riga'),
                QByteArray(b'Europe/Rome'),
                QByteArray(b'Europe/Samara'),
                QByteArray(b'Europe/San_Marino'),
                QByteArray(b'Europe/Sarajevo'),
                QByteArray(b'Europe/Saratov'),
                QByteArray(b'Europe/Simferopol'),
                QByteArray(b'Europe/Skopje'),
                QByteArray(b'Europe/Sofia'),
                QByteArray(b'Europe/Stockholm'),
                QByteArray(b'Europe/Tallinn'),
                QByteArray(b'Europe/Tirane'),
                QByteArray(b'Europe/Tiraspol'),
                QByteArray(b'Europe/Ulyanovsk'),
                QByteArray(b'Europe/Uzhgorod'),
                QByteArray(b'Europe/Vaduz'),
                QByteArray(b'Europe/Vatican'),
                QByteArray(b'Europe/Vienna'),
                QByteArray(b'Europe/Vilnius'),
                QByteArray(b'Europe/Volgograd'),
                QByteArray(b'Europe/Warsaw'),
                QByteArray(b'Europe/Zagreb'),
                QByteArray(b'Europe/Zaporozhye'),
                QByteArray(b'Europe/Zurich'),
                QByteArray(b'Factory'),
                QByteArray(b'GB'),
                QByteArray(b'GB-Eire'),
                QByteArray(b'GMT'),
                QByteArray(b'GMT+0'),
                QByteArray(b'GMT-0'),
                QByteArray(b'GMT0'),
                QByteArray(b'Greenwich'),
                QByteArray(b'HST'),
                QByteArray(b'Hongkong'),
                QByteArray(b'Iceland'),
                QByteArray(b'Indian/Antananarivo'),
                QByteArray(b'Indian/Chagos'),
                QByteArray(b'Indian/Christmas'),
                QByteArray(b'Indian/Cocos'),
                QByteArray(b'Indian/Comoro'),
                QByteArray(b'Indian/Kerguelen'),
                QByteArray(b'Indian/Mahe'),
                QByteArray(b'Indian/Maldives'),
                QByteArray(b'Indian/Mauritius'),
                QByteArray(b'Indian/Mayotte'),
                QByteArray(b'Indian/Reunion'),
                QByteArray(b'Iran'),
                QByteArray(b'Israel'),
                QByteArray(b'Jamaica'),
                QByteArray(b'Japan'),
                QByteArray(b'Kwajalein'),
                QByteArray(b'Libya'),
                QByteArray(b'MET'),
                QByteArray(b'MST'),
                QByteArray(b'MST7MDT'),
                QByteArray(b'Mexico/BajaNorte'),
                QByteArray(b'Mexico/BajaSur'),
                QByteArray(b'Mexico/General'),
                QByteArray(b'NZ'),
                QByteArray(b'NZ-CHAT'),
                QByteArray(b'Navajo'),
                QByteArray(b'PRC'),
                QByteArray(b'PST8PDT'),
                QByteArray(b'Pacific/Apia'),
                QByteArray(b'Pacific/Auckland'),
                QByteArray(b'Pacific/Bougainville'),
                QByteArray(b'Pacific/Chatham'),
                QByteArray(b'Pacific/Chuuk'),
                QByteArray(b'Pacific/Easter'),
                QByteArray(b'Pacific/Efate'),
                QByteArray(b'Pacific/Enderbury'),
                QByteArray(b'Pacific/Fakaofo'),
                QByteArray(b'Pacific/Fiji'),
                QByteArray(b'Pacific/Funafuti'),
                QByteArray(b'Pacific/Galapagos'),
                QByteArray(b'Pacific/Gambier'),
                QByteArray(b'Pacific/Guadalcanal'),
                QByteArray(b'Pacific/Guam'),
                QByteArray(b'Pacific/Honolulu'),
                QByteArray(b'Pacific/Johnston'),
                QByteArray(b'Pacific/Kanton'),
                QByteArray(b'Pacific/Kiritimati'),
                QByteArray(b'Pacific/Kosrae'),
                QByteArray(b'Pacific/Kwajalein'),
                QByteArray(b'Pacific/Majuro'),
                QByteArray(b'Pacific/Marquesas'),
                QByteArray(b'Pacific/Midway'),
                QByteArray(b'Pacific/Nauru'),
                QByteArray(b'Pacific/Niue'),
                QByteArray(b'Pacific/Norfolk'),
                QByteArray(b'Pacific/Noumea'),
                QByteArray(b'Pacific/Pago_Pago'),
                QByteArray(b'Pacific/Palau'),
                QByteArray(b'Pacific/Pitcairn'),
                QByteArray(b'Pacific/Pohnpei'),
                QByteArray(b'Pacific/Ponape'),
                QByteArray(b'Pacific/Port_Moresby'),
                QByteArray(b'Pacific/Rarotonga'),
                QByteArray(b'Pacific/Saipan'),
                QByteArray(b'Pacific/Samoa'),
                QByteArray(b'Pacific/Tahiti'),
                QByteArray(b'Pacific/Tarawa'),
                QByteArray(b'Pacific/Tongatapu'),
                QByteArray(b'Pacific/Truk'),
                QByteArray(b'Pacific/Wake'),
                QByteArray(b'Pacific/Wallis'),
                QByteArray(b'Pacific/Yap'),
                QByteArray(b'Poland'),
                QByteArray(b'Portugal'),
                QByteArray(b'ROC'),
                QByteArray(b'ROK'),
                QByteArray(b'Singapore'),
                QByteArray(b'Turkey'),
                QByteArray(b'UCT'),
                QByteArray(b'US/Alaska'),
                QByteArray(b'US/Aleutian'),
                QByteArray(b'US/Arizona'),
                QByteArray(b'US/Central'),
                QByteArray(b'US/East-Indiana'),
                QByteArray(b'US/Eastern'),
                QByteArray(b'US/Hawaii'),
                QByteArray(b'US/Indiana-Starke'),
                QByteArray(b'US/Michigan'),
                QByteArray(b'US/Mountain'),
                QByteArray(b'US/Pacific'),
                QByteArray(b'US/Samoa'),
                QByteArray(b'UTC'),
                QByteArray(b'UTC+00:00'),
                QByteArray(b'UTC+01:00'),
                QByteArray(b'UTC+02:00'),
                QByteArray(b'UTC+03:00'),
                QByteArray(b'UTC+03:30'),
                QByteArray(b'UTC+04:00'),
                QByteArray(b'UTC+04:30'),
                QByteArray(b'UTC+05:00'),
                QByteArray(b'UTC+05:30'),
                QByteArray(b'UTC+05:45'),
                QByteArray(b'UTC+06:00'),
                QByteArray(b'UTC+06:30'),
                QByteArray(b'UTC+07:00'),
                QByteArray(b'UTC+08:00'),
                QByteArray(b'UTC+08:30'),
                QByteArray(b'UTC+08:45'),
                QByteArray(b'UTC+09:00'),
                QByteArray(b'UTC+09:30'),
                QByteArray(b'UTC+10:00'),
                QByteArray(b'UTC+10:30'),
                QByteArray(b'UTC+11:00'),
                QByteArray(b'UTC+12:00'),
                QByteArray(b'UTC+12:45'),
                QByteArray(b'UTC+13:00'),
                QByteArray(b'UTC+14:00'),
                QByteArray(b'UTC-00:00'),
                QByteArray(b'UTC-01:00'),
                QByteArray(b'UTC-02:00'),
                QByteArray(b'UTC-03:00'),
                QByteArray(b'UTC-03:30'),
                QByteArray(b'UTC-04:00'),
                QByteArray(b'UTC-04:30'),
                QByteArray(b'UTC-05:00'),
                QByteArray(b'UTC-06:00'),
                QByteArray(b'UTC-07:00'),
                QByteArray(b'UTC-08:00'),
                QByteArray(b'UTC-09:00'),
                QByteArray(b'UTC-09:30'),
                QByteArray(b'UTC-10:00'),
                QByteArray(b'UTC-11:00'),
                QByteArray(b'UTC-12:00'),
                QByteArray(b'UTC-13:00'),
                QByteArray(b'UTC-14:00'),
                QByteArray(b'Universal'),
                QByteArray(b'W-SU'),
                QByteArray(b'WET'),
                QByteArray(b'Zulu'),
                QByteArray(b'posixrules')]))
    #  QList<QByteArray> QTimeZone::availableTimeZoneIds(int offsetSeconds)
    self.assertAnswer(
        QTimeZone.availableTimeZoneIds(2),
        QList[QByteArray]([QByteArray(b'UTC+00:00:02')]))
    self.assertAnswer(
        QTimeZone.availableTimeZoneIds(3),
        QList[QByteArray]([QByteArray(b'UTC+00:00:03')]))
    #  QList<QByteArray> QTimeZone::availableTimeZoneIds(QLocale::Territory
    #      territory)
    self.assertAnswer(
        QTimeZone.availableTimeZoneIds(QLocale.Country.Afghanistan),
        QList[QByteArray]([QByteArray(b'Asia/Kabul')]))
    self.assertAnswer(
        QTimeZone.availableTimeZoneIds(
            QLocale.Country.WallisAndFutunaIslands),
        QList[QByteArray]([QByteArray(b'Pacific/Wallis')]))

  def test_iana_id_to_windows_id(self) -> None:
    """What 'ianaIdToWindowsId' answers."""
    #  QByteArray QTimeZone::ianaIdToWindowsId(const QByteArray &ianaId)
    self.assertAnswer(
        QTimeZone.ianaIdToWindowsId(QByteArray(b'Hello World')),
        QByteArray(b''))
    self.assertAnswer(
        QTimeZone.ianaIdToWindowsId(QByteArray(b'abcdefgh')),
        QByteArray(b''))

  def test_windows_id_to_default_iana_id(self) -> None:
    """What 'windowsIdToDefaultIanaId' answers."""
    #  QByteArray QTimeZone::windowsIdToDefaultIanaId(const QByteArray
    #      &windowsId)
    self.assertAnswer(
        QTimeZone.windowsIdToDefaultIanaId(QByteArray(b'Hello World')),
        QByteArray(b''))
    self.assertAnswer(
        QTimeZone.windowsIdToDefaultIanaId(QByteArray(b'abcdefgh')),
        QByteArray(b''))
    #  QByteArray QTimeZone::windowsIdToDefaultIanaId(const QByteArray
    #      &windowsId, QLocale::Territory territory)
    self.assertAnswer(
        QTimeZone.windowsIdToDefaultIanaId(
            QByteArray(b'Hello World'), QLocale.Country.Afghanistan),
        QByteArray(b''))
    self.assertAnswer(
        QTimeZone.windowsIdToDefaultIanaId(
            QByteArray(b'abcdefgh'), QLocale.Country.WallisAndFutunaIslands),
        QByteArray(b''))

  def test_windows_id_to_iana_ids(self) -> None:
    """What 'windowsIdToIanaIds' answers."""
    #  QList<QByteArray> QTimeZone::windowsIdToIanaIds(const QByteArray
    #      &windowsId)
    self.assertAnswer(
        QTimeZone.windowsIdToIanaIds(QByteArray(b'Hello World')),
        QList[QByteArray]([]))
    self.assertAnswer(
        QTimeZone.windowsIdToIanaIds(QByteArray(b'abcdefgh')),
        QList[QByteArray]([]))
    #  QList<QByteArray> QTimeZone::windowsIdToIanaIds(const QByteArray
    #      &windowsId, QLocale::Territory territory)
    self.assertAnswer(
        QTimeZone.windowsIdToIanaIds(
            QByteArray(b'Hello World'), QLocale.Country.Afghanistan),
        QList[QByteArray]([]))
    self.assertAnswer(
        QTimeZone.windowsIdToIanaIds(
            QByteArray(b'abcdefgh'), QLocale.Country.WallisAndFutunaIslands),
        QList[QByteArray]([]))

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QTimeZone::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(empty.isValid(), False)

  def test_time_spec(self) -> None:
    """What 'timeSpec' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  Qt::TimeSpec QTimeZone::timeSpec() const
    self.assertAnswer(one.timeSpec(), Qt.TimeSpec.UTC)
    self.assertAnswer(other.timeSpec(), Qt.TimeSpec.OffsetFromUTC)
    self.assertAnswer(empty.timeSpec(), Qt.TimeSpec.TimeZone)

  def test_fixed_seconds_ahead_of_utc(self) -> None:
    """What 'fixedSecondsAheadOfUtc' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QTimeZone::fixedSecondsAheadOfUtc() const
    self.assertAnswer(one.fixedSecondsAheadOfUtc(), 0)
    self.assertAnswer(other.fixedSecondsAheadOfUtc(), 3600)
    self.assertAnswer(empty.fixedSecondsAheadOfUtc(), 0)

  def test_as_backend_zone(self) -> None:
    """What 'asBackendZone' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QTimeZone QTimeZone::asBackendZone() const
    self.assertAnswer(one.asBackendZone(), QTimeZone(QByteArray(b'UTC')))
    self.assertAnswer(
        other.asBackendZone(), QTimeZone(QByteArray(b'UTC+01:00')))
    self.assertAnswer(empty.asBackendZone(), QTimeZone())

  def test_has_alternative_name(self) -> None:
    """What 'hasAlternativeName' answers."""
    one, other = self.one, self.other
    #  bool QTimeZone::hasAlternativeName(QByteArrayView alias) const
    self.assertAnswer(
        one.hasAlternativeName(QByteArrayView(b'Hello World')), False)
    self.assertAnswer(
        other.hasAlternativeName(QByteArrayView(b'abcdefgh')), False)
    self.assertAnswer(
        one.hasAlternativeName(QByteArrayView(b'x=1; y=2')), False)
    self.assertAnswer(
        other.hasAlternativeName(QByteArrayView(b'Hello World')), False)

  def test_id(self) -> None:
    """What 'id' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QByteArray QTimeZone::id() const
    self.assertAnswer(one.id(), QByteArray(b'UTC'))
    self.assertAnswer(other.id(), QByteArray(b'UTC+01:00'))
    self.assertAnswer(empty.id(), QByteArray(b''))

  def test_territory(self) -> None:
    """What 'territory' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QLocale::Territory QTimeZone::territory() const
    self.assertAnswer(one.territory(), QLocale.Country.AnyTerritory)
    self.assertAnswer(other.territory(), QLocale.Country.AnyTerritory)
    self.assertAnswer(empty.territory(), QLocale.Country.AnyTerritory)

  def test_country(self) -> None:
    """What 'country' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QLocale::Country QTimeZone::country() const
    self.assertAnswer(one.country(), QLocale.Country.AnyTerritory)
    self.assertAnswer(other.country(), QLocale.Country.AnyTerritory)
    self.assertAnswer(empty.country(), QLocale.Country.AnyTerritory)

  def test_comment(self) -> None:
    """What 'comment' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QString QTimeZone::comment() const
    self.assertAnswer(one.comment(), '')
    self.assertAnswer(other.comment(), '')
    self.assertAnswer(empty.comment(), '')

  def test_display_name(self) -> None:
    """What 'displayName' answers."""
    one, other = self.one, self.other
    #  QString QTimeZone::displayName(const QDateTime &atDateTime, NameType
    #      nameType, const QLocale &locale) const
    self.assertAnswer(
        one.displayName(
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC)),
            QTimeZone.NameType.LongName,
            QLocale(QLocale.Language.German, QLocale.Country.Germany)),
        'Koordinierte Weltzeit')
    self.assertAnswer(
        other.displayName(
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600)),
            QTimeZone.NameType.OffsetName,
            QLocale(QLocale.Language.English, QLocale.Country.UnitedStates)),
        'UTC+01:00')
    #  QString QTimeZone::displayName(TimeType timeType, NameType nameType,
    #      const QLocale &locale) const
    self.assertAnswer(
        one.displayName(
            QTimeZone.TimeType.DaylightTime,
            QTimeZone.NameType.LongName,
            QLocale(QLocale.Language.German, QLocale.Country.Germany)),
        'GMT')
    self.assertAnswer(
        other.displayName(
            QTimeZone.TimeType.GenericTime,
            QTimeZone.NameType.OffsetName,
            QLocale(QLocale.Language.English, QLocale.Country.UnitedStates)),
        'UTC+01:00')

  def test_abbreviation(self) -> None:
    """What 'abbreviation' answers."""
    one, other = self.one, self.other
    #  QString QTimeZone::abbreviation(const QDateTime &atDateTime) const
    self.assertAnswer(
        one.abbreviation(
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC))),
        'UTC')
    self.assertAnswer(
        other.abbreviation(
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600))),
        'UTC+01:00')

  def test_offset_from_utc(self) -> None:
    """What 'offsetFromUtc' answers."""
    one, other = self.one, self.other
    #  int QTimeZone::offsetFromUtc(const QDateTime &atDateTime) const
    self.assertAnswer(
        one.offsetFromUtc(
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC))),
        0)
    self.assertAnswer(
        other.offsetFromUtc(
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600))),
        3600)

  def test_standard_time_offset(self) -> None:
    """What 'standardTimeOffset' answers."""
    one, other = self.one, self.other
    #  int QTimeZone::standardTimeOffset(const QDateTime &atDateTime) const
    self.assertAnswer(
        one.standardTimeOffset(
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC))),
        0)
    self.assertAnswer(
        other.standardTimeOffset(
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600))),
        3600)

  def test_daylight_time_offset(self) -> None:
    """What 'daylightTimeOffset' answers."""
    one, other = self.one, self.other
    #  int QTimeZone::daylightTimeOffset(const QDateTime &atDateTime) const
    self.assertAnswer(
        one.daylightTimeOffset(
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC))),
        0)
    self.assertAnswer(
        other.daylightTimeOffset(
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600))),
        0)

  def test_has_daylight_time(self) -> None:
    """What 'hasDaylightTime' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QTimeZone::hasDaylightTime() const
    self.assertAnswer(one.hasDaylightTime(), False)
    self.assertAnswer(other.hasDaylightTime(), False)
    self.assertAnswer(empty.hasDaylightTime(), False)

  def test_is_daylight_time(self) -> None:
    """What 'isDaylightTime' answers."""
    one, other = self.one, self.other
    #  bool QTimeZone::isDaylightTime(const QDateTime &atDateTime) const
    self.assertAnswer(
        one.isDaylightTime(
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC))),
        False)
    self.assertAnswer(
        other.isDaylightTime(
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600))),
        False)
    self.assertAnswer(
        one.isDaylightTime(
            QDateTime(
                QDate(2026, 7, 4),
                QTime(23, 59, 58, 7),
                QTimeZone(QTimeZone.Initialization.UTC))),
        False)
    self.assertAnswer(
        other.isDaylightTime(
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC))),
        False)

  def test_has_transitions(self) -> None:
    """What 'hasTransitions' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QTimeZone::hasTransitions() const
    self.assertAnswer(one.hasTransitions(), False)
    self.assertAnswer(other.hasTransitions(), False)
    self.assertAnswer(empty.hasTransitions(), False)

  def test_transitions(self) -> None:
    """What 'transitions' answers."""
    one, other = self.one, self.other
    #  OffsetDataList QTimeZone::transitions(const QDateTime &fromDateTime,
    #      const QDateTime &toDateTime) const
    self.assertEqual(
        len(
            one.transitions(
                QDateTime(
                    QDate(2024, 2, 29),
                    QTime(13, 45, 30, 250),
                    QTimeZone(QTimeZone.Initialization.UTC)),
                QDateTime(
                    QDate(1999, 12, 31),
                    QTime(6, 5, 4, 3),
                    QTimeZone.fromSecondsAheadOfUtc(3600)))),
        0)
    self.assertEqual(
        len(
            other.transitions(
                QDateTime(
                    QDate(1999, 12, 31),
                    QTime(6, 5, 4, 3),
                    QTimeZone.fromSecondsAheadOfUtc(3600)),
                QDateTime(
                    QDate(2026, 7, 4),
                    QTime(23, 59, 58, 7),
                    QTimeZone(QTimeZone.Initialization.UTC)))),
        0)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QTimeZone &lhs, const QTimeZone &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QTimeZone.fromSecondsAheadOfUtc(3600), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QTimeZone &lhs, const QTimeZone &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QTimeZone.fromSecondsAheadOfUtc(3600), False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &ds, const QTimeZone &tz)
    self.assertAnswer(
        self.written(one),
        QByteArray(
            b'\x00\x00\x00\x1c\x00Q\x00T\x00i\x00m\x00e\x00Z\x00o\x00n\x00'
            b'e\x00:\x00:\x00U\x00T\x00C'))
    self.assertAnswer(
        self.written(other),
        QByteArray(
            b'\x00\x00\x00\x18\x00A\x00h\x00e\x00a\x00d\x00O\x00f\x00U\x00'
            b't\x00c\x00B\x00y\x00\x00\x0e\x10'))
    #  QDebug operator<<(QDebug dbg, const QTimeZone &tz)
    self.assertAnswer(self.debugged(one), 'QTimeZone(QTimeZone::UTC) ')
    self.assertAnswer(self.debugged(other), 'QTimeZone(AheadOfUtcBy3600) ')

  def test_made(self) -> None:
    """What a new QTimeZone answers."""
    #  QTimeZone::QTimeZone()
    self.assertAnswer(QTimeZone(), QTimeZone())
    #  QTimeZone::QTimeZone(Initialization spec)
    self.assertAnswer(
        QTimeZone(QTimeZone.Initialization.UTC),
        QTimeZone(QTimeZone.Initialization.UTC))
    self.assertAnswer(
        QTimeZone(QTimeZone.Initialization.UTC),
        QTimeZone(QTimeZone.Initialization.UTC))
    #  QTimeZone::QTimeZone(int offsetSeconds)
    self.assertAnswer(QTimeZone(2), QTimeZone(QByteArray(b'UTC+00:00:02')))
    self.assertAnswer(QTimeZone(3), QTimeZone(QByteArray(b'UTC+00:00:03')))
    #  QTimeZone::QTimeZone(const QTimeZone &other)
    self.assertAnswer(
        QTimeZone(QTimeZone.fromSecondsAheadOfUtc(3600)),
        QTimeZone.fromSecondsAheadOfUtc(3600))
    self.assertAnswer(
        QTimeZone(QTimeZone.fromSecondsAheadOfUtc(-16200)),
        QTimeZone.fromSecondsAheadOfUtc(-16200))

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QTimeZone::swap(QTimeZone &other)
    given = QTimeZone(QTimeZone.Initialization.UTC)
    one.swap(given)
    self.assertAnswer(one, QTimeZone(QTimeZone.Initialization.UTC))
    self.assertAnswer(given, QTimeZone(QTimeZone.Initialization.UTC))
    given = QTimeZone.fromSecondsAheadOfUtc(3600)
    other.swap(given)
    self.assertAnswer(other, QTimeZone.fromSecondsAheadOfUtc(3600))
    self.assertAnswer(given, QTimeZone.fromSecondsAheadOfUtc(3600))
