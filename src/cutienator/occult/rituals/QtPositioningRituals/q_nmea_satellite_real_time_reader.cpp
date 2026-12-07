//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/6.12.0/QtPositioning/private/qnmeasatelliteinfosource_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtPositioning/private/qpositioningglobal_p.h>
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qnmeasatelliteinfosource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/qnmeasatelliteinfosource.h>
#include <QtPositioning/private/qnmeasatelliteinfosource_p.h>
#include <QtPositioning/private/qgeosatelliteinfo_p.h>
#include <QtPositioning/private/qgeosatelliteinfosource_p.h>
#include <QtPositioning/private/qlocationutils_p.h>
#include <QtCore/QIODevice>
#include <QtCore/QBasicTimer>
#include <QtCore/QTimerEvent>
#include <QtCore/QTimer>
#include <array>
#include <QtCore/QDebug>
#include <QtCore/QtNumeric>
#include <QtPositioning/qgeosatelliteinfo.h>
#include <QtPositioning/private/qgeosatelliteinfo_p.h>
#include <QtCore/QHash>
#include <QtCore/QDebug>
#include <QtCore/QDataStream>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtpositioning/src/positioning/qnmeasatelliteinfosource.cpp, line 22, as local:qnmeasatelliteinfosource.cpp:QGeoSatelliteInfoPrivateNmea
#if USE_SATELLITE_NMEA_PIMPL
class QGeoSatelliteInfoPrivateNmea : public QGeoSatelliteInfoPrivate
{
public:
    QGeoSatelliteInfoPrivateNmea(const QGeoSatelliteInfoPrivate &other);
    QGeoSatelliteInfoPrivateNmea(const QGeoSatelliteInfoPrivateNmea &other);
    virtual ~QGeoSatelliteInfoPrivateNmea();

    QList<QByteArray> nmeaSentences;
};
#endif  // USE_SATELLITE_NMEA_PIMPL

//  from ../qtpositioning/src/positioning/qnmeasatelliteinfosource.cpp, line 32, as local:qnmeasatelliteinfosource.cpp:QGeoSatelliteInfoPrivateNmea::QGeoSatelliteInfoPrivateNmea
#if USE_SATELLITE_NMEA_PIMPL
inline QGeoSatelliteInfoPrivateNmea::QGeoSatelliteInfoPrivateNmea(const QGeoSatelliteInfoPrivate &other)
    : QGeoSatelliteInfoPrivate(other)
{
}
#endif  // USE_SATELLITE_NMEA_PIMPL

//  from ../qtpositioning/src/positioning/qnmeasatelliteinfosource.cpp, line 43, as local:qnmeasatelliteinfosource.cpp:QGeoSatelliteInfoPrivateNmea::~QGeoSatelliteInfoPrivateNmea
#if USE_SATELLITE_NMEA_PIMPL
inline QGeoSatelliteInfoPrivateNmea::~QGeoSatelliteInfoPrivateNmea() {}
#endif  // USE_SATELLITE_NMEA_PIMPL

//  from ../qtpositioning/src/positioning/qnmeasatelliteinfosource.cpp, line 829, as _ZN20QNmeaSatelliteReaderC2EP31QNmeaSatelliteInfoSourcePrivate
inline QNmeaSatelliteReader::QNmeaSatelliteReader(QNmeaSatelliteInfoSourcePrivate *sourcePrivate)
    : m_proxy(sourcePrivate)
{
}

//  from ../qtpositioning/src/positioning/qnmeasatelliteinfosource.cpp, line 834, as _ZN20QNmeaSatelliteReaderD2Ev
inline QNmeaSatelliteReader::~QNmeaSatelliteReader()
{
}

//  from ../qtpositioning/src/positioning/qnmeasatelliteinfosource.cpp, line 843, as _ZN28QNmeaSatelliteRealTimeReader17readAvailableDataEv
inline void QNmeaSatelliteRealTimeReader::readAvailableData()
{
    while (m_proxy->m_device->canReadLine())
        m_proxy->processNmeaData(m_proxy->m_pendingUpdate);
    m_proxy->notifyNewUpdate();
}

//  from ../qtpositioning/src/positioning/qnmeasatelliteinfosource.cpp, line 54, as _ZN31QNmeaSatelliteInfoSourcePrivate15notifyNewUpdateEv
inline void QNmeaSatelliteInfoSourcePrivate::notifyNewUpdate()
{
    if (m_pendingUpdate.isValid() && m_pendingUpdate.isFresh()) {
        if (m_requestTimer && m_requestTimer->isActive()) { // User called requestUpdate()
            m_requestTimer->stop();
            emitUpdated(m_pendingUpdate, true);
        } else if (m_invokedStart) { // user called startUpdates()
            if (m_updateTimer && m_updateTimer->isActive()) { // update interval > 0
                // for periodic updates, only want the most recent update
                if (m_noUpdateLastInterval) {
                    // if the update was invalid when timerEvent was last called, a valid update
                    // should be sent ASAP
                    emitPendingUpdate(); // m_noUpdateLastInterval handled in there.
                }
            } else { // update interval <= 0, send anything new ASAP
                m_noUpdateLastInterval = !emitUpdated(m_pendingUpdate, false);
            }
        }
    }
}

//  from ../qtpositioning/src/positioning/qnmeasatelliteinfosource.cpp, line 298, as _ZN31QNmeaSatelliteInfoSourcePrivate11emitUpdatedER24QNmeaSatelliteInfoUpdateb
inline bool QNmeaSatelliteInfoSourcePrivate::emitUpdated(QNmeaSatelliteInfoUpdate &update,
                                                  bool fromRequestUpdate)
{
    bool emitted = false;
    if (!update.isFresh())
        return emitted;

    update.consume();
    bool inUseUpdated = false;
    bool inViewUpdated = false;
    if (!fromRequestUpdate) {
        // we need to send update if information from at least one satellite
        // systems has changed
        for (auto it = update.m_satellites.cbegin(); it != update.m_satellites.cend(); ++it) {
            inUseUpdated |=
                    it->satellitesInUse != m_lastUpdate.m_satellites[it.key()].satellitesInUse;
            inViewUpdated |=
                    it->satellitesInView != m_lastUpdate.m_satellites[it.key()].satellitesInView;
        }
    } else {
        // if we come here from requestUpdate(), we need to emit, even if the data
        // didn't really change
        inUseUpdated = true;
        inViewUpdated = true;
    }

    m_lastUpdate = update;
    if (update.m_validInUse && inUseUpdated) {
        emit m_source->satellitesInUseUpdated(update.allSatellitesInUse());
        emitted = true;
    }
    if (update.m_validInView && inViewUpdated) {
        emit m_source->satellitesInViewUpdated(update.allSatellitesInView());
        emitted = true;
    }
    return emitted;
}

//  from ../qtpositioning/src/positioning/qnmeasatelliteinfosource.cpp, line 75, as _ZN31QNmeaSatelliteInfoSourcePrivate15processNmeaDataER24QNmeaSatelliteInfoUpdate
inline void QNmeaSatelliteInfoSourcePrivate::processNmeaData(QNmeaSatelliteInfoUpdate &updateInfo)
{
    char buf[1024];
    qint64 size = m_device->readLine(buf, sizeof(buf));
    if (size <= 0)
        return;

    QList<int> satInUse;
    const auto satSystemType = m_source->parseSatellitesInUseFromNmea(QByteArrayView{buf,static_cast<qsizetype>(size)},
                                                                      satInUse);
    if (satSystemType != QGeoSatelliteInfo::Undefined) {
        const bool res = updateInfo.setSatellitesInUse(satSystemType, satInUse);
#if USE_SATELLITE_NMEA_PIMPL
        if (res) {
            updateInfo.gsa = QByteArray(buf, size);
            auto &info = updateInfo.m_satellites[satSystemType];
            if (!info.satellitesInUse.isEmpty()) {
                for (auto &s : info.satellitesInUse) {
                    static_cast<QGeoSatelliteInfoPrivateNmea *>(QGeoSatelliteInfoPrivate::get(s))
                            ->nmeaSentences.append(updateInfo.gsa);
                }
                for (auto &s : info.satellitesInView) {
                    static_cast<QGeoSatelliteInfoPrivateNmea *>(QGeoSatelliteInfoPrivate::get(s))
                            ->nmeaSentences.append(updateInfo.gsa);
                }
            }
        }
#else
        Q_UNUSED(res)
#endif // USE_SATELLITE_NMEA_PIMPL
    } else {
        // Here we have the assumption that multiple parts of GSV sentence
        // come one after another. At least this is how it should be.
        auto systemType = QGeoSatelliteInfo::Undefined;
        const auto parserStatus = m_source->parseSatelliteInfoFromNmea(
                QByteArrayView{buf,static_cast<qsizetype>(size)}, updateInfo.m_satellitesInViewParsed, systemType);
        if (parserStatus == QNmeaSatelliteInfoSource::PartiallyParsed) {
            updateInfo.m_satellites[systemType].updatingGSV = true;
#if USE_SATELLITE_NMEA_PIMPL
            updateInfo.gsv.append(QByteArray(buf, size));
#endif
        } else if (parserStatus == QNmeaSatelliteInfoSource::FullyParsed) {
#if USE_SATELLITE_NMEA_PIMPL
            updateInfo.gsv.append(QByteArray(buf, size));
            for (int i = 0; i < updateInfo.m_satellitesInViewParsed.size(); i++) {
                const QGeoSatelliteInfo &s = updateInfo.m_satellitesInViewParsed.at(i);
                QGeoSatelliteInfoPrivateNmea *pimpl =
                        new QGeoSatelliteInfoPrivateNmea(*QGeoSatelliteInfoPrivate::get(s));
                pimpl->nmeaSentences.append(updateInfo.gsa);
                pimpl->nmeaSentences.append(updateInfo.gsv);
                updateInfo.m_satellitesInViewParsed.replace(i, QGeoSatelliteInfo(*pimpl));
            }
            updateInfo.gsv.clear();
#endif
            updateInfo.setSatellitesInView(systemType, updateInfo.m_satellitesInViewParsed);
        }
    }
}

//  from ../qtpositioning/src/positioning/qgeosatelliteinfo.cpp, line 397, as _ZN24QGeoSatelliteInfoPrivate3getERK17QGeoSatelliteInfo
inline QGeoSatelliteInfoPrivate *QGeoSatelliteInfoPrivate::get(const QGeoSatelliteInfo &info)
{
    return info.d.data();
}

//  from ../qtpositioning/src/positioning/qgeosatelliteinfo.cpp, line 378, as _ZN24QGeoSatelliteInfoPrivateC2ERKS_
inline QGeoSatelliteInfoPrivate::QGeoSatelliteInfoPrivate(const QGeoSatelliteInfoPrivate &other)
    : QSharedData(other)
{
    signal = other.signal;
    satId = other.satId;
    system = other.system;
    doubleAttribs = other.doubleAttribs;
}

//  from ../qtpositioning/src/positioning/qgeosatelliteinfo.cpp, line 387, as _ZN24QGeoSatelliteInfoPrivateD2Ev
inline QGeoSatelliteInfoPrivate::~QGeoSatelliteInfoPrivate() {}

//  from ../qtpositioning/src/positioning/qnmeasatelliteinfosource.cpp, line 737, as _ZN24QNmeaSatelliteInfoUpdate18setSatellitesInUseEN17QGeoSatelliteInfo15SatelliteSystemERK5QListIiE
inline bool QNmeaSatelliteInfoUpdate::setSatellitesInUse(QGeoSatelliteInfo::SatelliteSystem system,
                                                  const QList<int> &inUse)
{
    if (system == QGeoSatelliteInfo::Undefined || system == QGeoSatelliteInfo::Multiple)
        return false; // No way to determine satellite system

    SatelliteInfo &info = m_satellites[system];
    info.satellitesInUse.clear();

    info.satellitesInUseReceived = true;
    info.inUseIds = inUse;

    if (info.updatingGSV) {
        info.validInView = false;
        m_validInView = false;
        return false;
    }

    for (const auto id : inUse) {
        bool found = false;
        for (const auto &s : std::as_const(info.satellitesInView)) {
            if (s.satelliteIdentifier() == id) {
                info.satellitesInUse.append(s);
                found = true;
                break;
            }
        }
        if (!found) {
            // satellites in use are not in view -> related GSV is not yet received
            info.satellitesInView.clear();
            info.validInView = false;
            m_validInView = false;
            return false;
        }
    }

    info.inUseIds.clear(); // make sure we remove all obsolete cache

    info.validInUse = true;
    m_fresh = true;
    m_validInUse = calculateValidInUse();

    return true;
}

//  from ../qtpositioning/src/positioning/qnmeasatelliteinfosource.cpp, line 673, as _ZN24QNmeaSatelliteInfoUpdate19setSatellitesInViewEN17QGeoSatelliteInfo15SatelliteSystemERK5QListIS0_E
inline void QNmeaSatelliteInfoUpdate::setSatellitesInView(QGeoSatelliteInfo::SatelliteSystem system,
                                                   const QList<QGeoSatelliteInfo> &inView)
{
    auto &info = m_satellites[system];
    info.updatingGSV = false;

    info.satellitesInView = inView;
    info.validInView = true;

    if (!info.satellitesInUseReceived) {
        // Normally a GSA message should come after a GSV message. If this flag
        // is not set, we have received 2 consecutive GSV messages for this
        // system without a GSA in between.
        // This means that we could actually receive a $GNGSA empty message for
        // this specific type. As it had no ids and GN talker id, we could not
        // determine system type. This most probably means that we have no
        // satellites in use for this system type.
        // Clear satellites in use, if any.
        info.satellitesInUse.clear();
        info.inUseIds.clear();
        info.validInUse = true;
    }
    info.satellitesInUseReceived = false;

    if (info.satellitesInView.isEmpty()) {
        // If we received an empty list of satellites in view, then the list of
        // satellites in use will also be empty, so we would not be able to
        // match it with correct system type in case of $GNGSA message. Clear
        // the list in advance.
        info.satellitesInUse.clear();
        info.inUseIds.clear();
        info.validInUse = true;
    } else if (!info.inUseIds.isEmpty()) {
        // We have some satellites in use cached. Check if we have received the
        // proper GSV for them.
        info.satellitesInUse.clear();
        info.validInUse = false;
        bool corrupt = false;
        const auto inUseIds = std::exchange(info.inUseIds, {});
        for (const auto id : inUseIds) {
            bool found = false;
            for (const auto &s : std::as_const(info.satellitesInView)) {
                if (s.satelliteIdentifier() == id) {
                    info.satellitesInUse.append(s);
                    found = true;
                    break;
                }
            }
            if (!found) {
                // The previoulsy received GSA is incorrect or not related to
                // this GSV
                info.satellitesInUse.clear();
                corrupt = true;
                break;
            }
        }
        info.validInUse = !corrupt;
    }

    m_validInUse = calculateValidInUse();
    m_validInView = calculateValidInView();
    m_fresh = true;
}

//  from ../qtpositioning/src/positioning/qnmeasatelliteinfosource.cpp, line 220, as _ZN31QNmeaSatelliteInfoSourcePrivate17emitPendingUpdateEv
inline void QNmeaSatelliteInfoSourcePrivate::emitPendingUpdate()
{
    if (m_pendingUpdate.isValid() && m_pendingUpdate.isFresh()) {
        m_updateTimeoutSent = false;
        m_noUpdateLastInterval = false;
        if (!emitUpdated(m_pendingUpdate, false))
            m_noUpdateLastInterval = true;
        // m_pendingUpdate.clear(); // Do not clear, it will be incrementally updated
    } else { // invalid or not fresh update
        if (m_noUpdateLastInterval && !m_updateTimeoutSent) {
            m_updateTimeoutSent = true;
            m_source->setError(QGeoSatelliteInfoSource::UpdateTimeoutError);
        }
        m_noUpdateLastInterval = true;
    }
}

//  from ../qtpositioning/src/positioning/qnmeasatelliteinfosource.cpp, line 787, as _ZNK24QNmeaSatelliteInfoUpdate7isFreshEv
inline bool QNmeaSatelliteInfoUpdate::isFresh() const
{
    return m_fresh;
}

//  from ../qtpositioning/src/positioning/qnmeasatelliteinfosource.cpp, line 805, as _ZNK24QNmeaSatelliteInfoUpdate7isValidEv
inline bool QNmeaSatelliteInfoUpdate::isValid() const
{
    // GSV without GSA is valid. GSA with outdated but still matching GSV also valid.
    return m_validInView || m_validInUse;
}

//  from ../qtpositioning/src/positioning/qnmeasatelliteinfosource.cpp, line 782, as _ZN24QNmeaSatelliteInfoUpdate7consumeEv
inline void QNmeaSatelliteInfoUpdate::consume()
{
    m_fresh = false;
}

//  from ../qtpositioning/src/positioning/qnmeasatelliteinfosource.cpp, line 657, as _ZNK24QNmeaSatelliteInfoUpdate18allSatellitesInUseEv
inline QList<QGeoSatelliteInfo> QNmeaSatelliteInfoUpdate::allSatellitesInUse() const
{
    QList<QGeoSatelliteInfo> result;
    for (const auto &s : m_satellites)
        result.append(s.satellitesInUse);
    return result;
}

//  from ../qtpositioning/src/positioning/qnmeasatelliteinfosource.cpp, line 665, as _ZNK24QNmeaSatelliteInfoUpdate19allSatellitesInViewEv
inline QList<QGeoSatelliteInfo> QNmeaSatelliteInfoUpdate::allSatellitesInView() const
{
    QList<QGeoSatelliteInfo> result;
    for (const auto &s : m_satellites)
        result.append(s.satellitesInView);
    return result;
}

//  from ../qtpositioning/src/positioning/qnmeasatelliteinfosource.cpp, line 811, as _ZNK24QNmeaSatelliteInfoUpdate19calculateValidInUseEv
inline bool QNmeaSatelliteInfoUpdate::calculateValidInUse() const
{
    for (const auto &s : m_satellites) {
        if (!s.validInUse)
            return false;
    }
    return true;
}

//  from ../qtpositioning/src/positioning/qnmeasatelliteinfosource.cpp, line 820, as _ZNK24QNmeaSatelliteInfoUpdate20calculateValidInViewEv
inline bool QNmeaSatelliteInfoUpdate::calculateValidInView() const
{
    for (const auto &s : m_satellites) {
        if (!s.validInView)
            return false;
    }
    return true;
}

//  from ../qtpositioning/src/positioning/qnmeasatelliteinfosource.cpp, line 838, as _ZN28QNmeaSatelliteRealTimeReaderC1EP31QNmeaSatelliteInfoSourcePrivate
inline QNmeaSatelliteRealTimeReader::QNmeaSatelliteRealTimeReader(QNmeaSatelliteInfoSourcePrivate *sourcePrivate)
    : QNmeaSatelliteReader(sourcePrivate)
{
}
//  -----------------------------------------------------------------------

//  A QNmeaSatelliteRealTimeReader that Python can take functions over in. Every QNmeaSatelliteRealTimeReader
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQNmeaSatelliteRealTimeReaderCall0)(const void *, int *);
class CuteQNmeaSatelliteRealTimeReader : public QNmeaSatelliteRealTimeReader {
public:
  using QNmeaSatelliteRealTimeReader::QNmeaSatelliteRealTimeReader;
  CuteQNmeaSatelliteRealTimeReader(const QNmeaSatelliteRealTimeReader & other) : QNmeaSatelliteRealTimeReader(other) {}
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN20QNmeaSatelliteReader17readAvailableDataEv")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QNmeaSatelliteRealTimeReader::readAvailableData()
  void readAvailableData() override {
    if (taken[0]) {
      int handled = 0;
      CuteQNmeaSatelliteRealTimeReaderCall0 call = reinterpret_cast<CuteQNmeaSatelliteRealTimeReaderCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QNmeaSatelliteRealTimeReader::readAvailableData();
  }
};

//  void QNmeaSatelliteRealTimeReader::readAvailableData()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QNmeaSatelliteRealTimeReader17readAvailableDataEv(
    QNmeaSatelliteRealTimeReader *self) {
  self->readAvailableData();
}

//  QNmeaSatelliteRealTimeReader::~QNmeaSatelliteRealTimeReader()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QNmeaSatelliteRealTimeReaderD1Ev(
    QNmeaSatelliteRealTimeReader *self) {
  delete self;
}

//  a Python function taken by a CuteQNmeaSatelliteRealTimeReader, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QNmeaSatelliteRealTimeReader(
    QNmeaSatelliteRealTimeReader *self,
    const char *key,
    void *call) {
  return static_cast<CuteQNmeaSatelliteRealTimeReader *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QNmeaSatelliteRealTimeReader::QNmeaSatelliteRealTimeReader(QNmeaSatellite
//      InfoSourcePrivate *sourcePrivate)
extern "C" Q_DECL_EXPORT
QNmeaSatelliteRealTimeReader *ritual_ZN28QNmeaSatelliteRealTimeReaderC1EP31QNmeaSatelliteInfoSourcePrivate(
    QNmeaSatelliteInfoSourcePrivate *sourcePrivate) {
  return new CuteQNmeaSatelliteRealTimeReader(sourcePrivate);
}

//  QNmeaSatelliteRealTimeReader::QNmeaSatelliteRealTimeReader(const
//      QNmeaSatelliteRealTimeReader &other)
extern "C" Q_DECL_EXPORT
QNmeaSatelliteRealTimeReader *ritual_ZN28QNmeaSatelliteRealTimeReaderC1ERKS_(
    const QNmeaSatelliteRealTimeReader *other) {
  return new CuteQNmeaSatelliteRealTimeReader(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QNmeaSatelliteRealTimeReader, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNmeaSatelliteRealTimeReader() {
  return new QMetaType(QMetaType::fromType<QNmeaSatelliteRealTimeReader>());
}
