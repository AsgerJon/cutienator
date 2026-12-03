//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/qvalue3daxisformatter_p.h, Qt
//  6.12.0.
//  Edited by hand on 2026-11-26: moc's output for
//  'QValue3DAxisFormatterPrivate' is pasted in, cut from what the moc of Qt
//  6.12.0 writes for its header: Qt's library keeps it to itself; added are
//  4 rituals that lean on what moc writes for a class of the part Qt keeps
//  to itself, whose ritual file carries moc's output, drafted by a copy of
//  the generator that lets those names through. A copy of a meta-object is a
//  second one: 'qobject_cast' between it and Qt's own does not match. Kept
//  as it is when the generator runs again.
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/qvalue3daxisformatter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#include <QtDataVisualization/private/qvalue3daxisformatter_p.h>
#include <QtDataVisualization/private/qvalue3daxis_p.h>
#include <QtDataVisualization/private/utils_p.h>
#include <QtGui/QPainter>
#include <QtGui/QOpenGLContext>
#include <QtGui/QOffscreenSurface>
#include <QtGui/qquaternion.h>
#include <QtCore/QCoreApplication>
#include <QtCore/QRegularExpression>
#include <QtCore/QLocale>
#include <QtDataVisualization/private/qvalue3daxis_p.h>
#include <QtDataVisualization/private/qvalue3daxisformatter_p.h>
#include <QtDataVisualization/private/abstract3dcontroller_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from QtDataVisualization__QValue3DAxisFormatterPrivate.cpp, line 1, as moc:QValue3DAxisFormatterPrivate
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN28QValue3DAxisFormatterPrivateE_t {};
} // unnamed namespace

template <> constexpr inline auto QValue3DAxisFormatterPrivate::qt_create_metaobjectdata<qt_meta_tag_ZN28QValue3DAxisFormatterPrivateE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QValue3DAxisFormatterPrivate",
        "markDirtyNoLabelChange",
        ""
    };

    QtMocHelpers::UintData qt_methods {
        // Slot 'markDirtyNoLabelChange'
        QtMocHelpers::SlotData<void()>(1, 2, QMC::AccessPublic, QMetaType::Void),
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QValue3DAxisFormatterPrivate, qt_meta_tag_ZN28QValue3DAxisFormatterPrivateE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QValue3DAxisFormatterPrivate::staticMetaObject = { {
    QMetaObject::SuperData::link<QObject::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN28QValue3DAxisFormatterPrivateE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN28QValue3DAxisFormatterPrivateE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN28QValue3DAxisFormatterPrivateE_t>.metaTypes,
    nullptr
} };

void QValue3DAxisFormatterPrivate::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QValue3DAxisFormatterPrivate *>(_o);
    if (_c == QMetaObject::InvokeMetaMethod) {
        switch (_id) {
        case 0: _t->markDirtyNoLabelChange(); break;
        default: ;
        }
    }
    (void)_a;
}

const QMetaObject *QValue3DAxisFormatterPrivate::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QValue3DAxisFormatterPrivate::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN28QValue3DAxisFormatterPrivateE_t>.strings))
        return static_cast<void*>(this);
    return QObject::qt_metacast(_clname);
}

int QValue3DAxisFormatterPrivate::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QObject::qt_metacall(_c, _id, _a);
    if (_id < 0)
        return _id;
    if (_c == QMetaObject::InvokeMetaMethod) {
        if (_id < 1)
            qt_static_metacall(this, _c, _id, _a);
        _id -= 1;
    }
    if (_c == QMetaObject::RegisterMethodArgumentMetaType) {
        if (_id < 1)
            *reinterpret_cast<QMetaType *>(_a[0]) = QMetaType();
        _id -= 1;
    }
    return _id;
}
QT_WARNING_POP

//  from ../qtdatavis3d/src/datavisualization/axis/qvalue3daxisformatter.cpp, line 440, as _ZN28QValue3DAxisFormatterPrivate22markDirtyNoLabelChangeEv
inline void QValue3DAxisFormatterPrivate::markDirtyNoLabelChange()
{
    markDirty(false);
}

//  from ../qtdatavis3d/src/datavisualization/axis/qvalue3daxisformatter.cpp, line 307, as _ZN28QValue3DAxisFormatterPrivateD0Ev
inline QValue3DAxisFormatterPrivate::~QValue3DAxisFormatterPrivate()
{
}

//  from ../qtdatavis3d/src/datavisualization/utils/utils.cpp, line 197, as _ZN5Utils14preParseFormatERK7QStringRS0_S3_RiRc
inline Utils::ParamType Utils::preParseFormat(const QString &format, QString &preStr, QString &postStr,
                                       int &precision, char &formatSpec)
{
    static QRegularExpression formatMatcher(QStringLiteral("^([^%]*)%([\\-\\+#\\s\\d\\.lhjztL]*)([dicuoxfegXFEG])(.*)$"));
    static QRegularExpression precisionMatcher(QStringLiteral("\\.(\\d+)"));

    Utils::ParamType retVal;

    QRegularExpressionMatch formatMatch = formatMatcher.match(format, 0);

    if (formatMatch.hasMatch()) {
        preStr = formatMatch.captured(1);
        // Six and 'g' are defaults in Qt API
        precision = 6;
        if (!formatMatch.captured(2).isEmpty()) {
            QRegularExpressionMatch precisionMatch = precisionMatcher.match(formatMatch.captured(2),
                                                                            0);
            if (precisionMatch.hasMatch())
                precision = precisionMatch.captured(1).toInt();
        }
        if (formatMatch.captured(3).isEmpty())
            formatSpec = 'g';
        else
            formatSpec = formatMatch.captured(3).at(0).toLatin1();
        postStr = formatMatch.captured(4);
        retVal = mapFormatCharToParamType(formatSpec);
    } else {
        retVal = ParamTypeUnknown;
        // The out parameters are irrelevant in unknown case
    }

    return retVal;
}

//  from ../qtdatavis3d/src/datavisualization/utils/utils.cpp, line 248, as _ZN5Utils18formatLabelSprintfERK10QByteArrayNS_9ParamTypeEd
inline QString Utils::formatLabelSprintf(const QByteArray &format, Utils::ParamType paramType, qreal value)
{
    switch (paramType) {
    case ParamTypeInt:
        return QString::asprintf(format.constData(), qint64(value));
    case ParamTypeUInt:
        return QString::asprintf(format.constData(), quint64(value));
    case ParamTypeReal:
        return QString::asprintf(format.constData(), value);
    default:
        // Return format string to detect errors. Bars selection label logic also depends on this.
        return QString::fromUtf8(format);
    }
}

//  from ../qtdatavis3d/src/datavisualization/utils/utils.cpp, line 263, as _ZN5Utils20formatLabelLocalizedENS_9ParamTypeEdRK7QLocaleRK7QStringS6_icRK10QByteArray
inline QString Utils::formatLabelLocalized(Utils::ParamType paramType, qreal value,
                                    const QLocale &locale, const QString &preStr, const QString &postStr,
                                    int precision, char formatSpec, const QByteArray &format)
{
    switch (paramType) {
    case ParamTypeInt:
    case ParamTypeUInt:
        return preStr + locale.toString(qint64(value)) + postStr;
    case ParamTypeReal:
        return preStr + locale.toString(value, formatSpec, precision) + postStr;
    default:
        // Return format string to detect errors. Bars selection label logic also depends on this.
        return QString::fromUtf8(format);
    }
}

//  from ../qtdatavis3d/src/datavisualization/axis/qvalue3daxis.cpp, line 314, as _ZN19QValue3DAxisPrivate17emitLabelsChangedEv
inline void QValue3DAxisPrivate::emitLabelsChanged()
{
    m_labelsDirty = true;
    emit q_ptr->labelsChanged();
}

//  from ../qtdatavis3d/src/datavisualization/utils/utils.cpp, line 231, as _ZN5Utils24mapFormatCharToParamTypeEc
inline Utils::ParamType Utils::mapFormatCharToParamType(char formatSpec)
{
    ParamType retVal = ParamTypeUnknown;
    if (formatSpec == 'd' || formatSpec == 'i' || formatSpec == 'c') {
        retVal = ParamTypeInt;
    } else if (formatSpec == 'u' || formatSpec == 'o'
               || formatSpec == 'x'|| formatSpec == 'X') {
        retVal = ParamTypeUInt;
    } else if (formatSpec == 'f' || formatSpec == 'F'
               || formatSpec == 'e' || formatSpec == 'E'
               || formatSpec == 'g' || formatSpec == 'G') {
        retVal = ParamTypeReal;
    }

    return retVal;
}

//  from ../qtdatavis3d/src/datavisualization/axis/qvalue3daxisformatter.cpp, line 290, as _ZN28QValue3DAxisFormatterPrivateC1EP21QValue3DAxisFormatter
inline QValue3DAxisFormatterPrivate::QValue3DAxisFormatterPrivate(QValue3DAxisFormatter *q)
    : QObject(0),
      q_ptr(q),
      m_needsRecalculate(true),
      m_min(0.0f),
      m_max(0.0f),
      m_rangeNormalizer(0.0f),
      m_axis(0),
      m_preparsedParamType(Utils::ParamTypeUnknown),
      m_allowNegatives(true),
      m_allowZero(true),
      m_formatPrecision(6), // 6 and 'g' are defaults in Qt API for format precision and spec
      m_formatSpec('g'),
      m_cLocaleInUse(true)
{
}

//  from ../qtdatavis3d/src/datavisualization/axis/qvalue3daxisformatter.cpp, line 311, as _ZN28QValue3DAxisFormatterPrivate11recalculateEv
inline void QValue3DAxisFormatterPrivate::recalculate()
{
    // Only recalculate if we need to and have m_axis pointer. If we do not have
    // m_axis, either we are not attached to an axis or this is a renderer cache.
    if (m_axis && m_needsRecalculate) {
        m_min = m_axis->min();
        m_max = m_axis->max();
        m_rangeNormalizer = (m_max - m_min);

        q_ptr->recalculate();
        m_needsRecalculate = false;
    }
}

//  from ../qtdatavis3d/src/datavisualization/axis/qvalue3daxisformatter.cpp, line 325, as _ZN28QValue3DAxisFormatterPrivate13doRecalculateEv
inline void QValue3DAxisFormatterPrivate::doRecalculate()
{
    int segmentCount = m_axis->segmentCount();
    int subGridCount = m_axis->subSegmentCount() - 1;
    QString labelFormat =  m_axis->labelFormat();

    m_gridPositions.resize(segmentCount + 1);
    m_subGridPositions.resize(segmentCount * subGridCount);

    m_labelPositions.resize(segmentCount + 1);
    m_labelStrings.clear();
    m_labelStrings.reserve(segmentCount + 1);

    // Use qreals for intermediate calculations for better accuracy on label values
    qreal segmentStep = 1.0 / qreal(segmentCount);
    qreal subSegmentStep = 0;
    if (subGridCount > 0)
        subSegmentStep = segmentStep / qreal(subGridCount + 1);

    // Calculate positions
    qreal rangeNormalizer = qreal(m_max - m_min);
    for (int i = 0; i < segmentCount; i++) {
        qreal gridValue = segmentStep * qreal(i);
        m_gridPositions[i] = float(gridValue);
        m_labelPositions[i] = float(gridValue);
        m_labelStrings << q_ptr->stringForValue(gridValue * rangeNormalizer + qreal(m_min),
                                                labelFormat);
        if (m_subGridPositions.size()) {
            for (int j = 0; j < subGridCount; j++)
                m_subGridPositions[i * subGridCount + j] = gridValue + subSegmentStep * (j + 1);
        }
    }

    // Ensure max value doesn't suffer from any rounding errors
    m_gridPositions[segmentCount] = 1.0f;
    m_labelPositions[segmentCount] = 1.0f;
    m_labelStrings << q_ptr->stringForValue(qreal(m_max), labelFormat);
}

//  from ../qtdatavis3d/src/datavisualization/axis/qvalue3daxisformatter.cpp, line 364, as _ZN28QValue3DAxisFormatterPrivate12populateCopyER21QValue3DAxisFormatter
inline void QValue3DAxisFormatterPrivate::populateCopy(QValue3DAxisFormatter &copy)
{
    recalculate();
    q_ptr->populateCopy(copy);
}

//  from ../qtdatavis3d/src/datavisualization/axis/qvalue3daxisformatter.cpp, line 370, as _ZN28QValue3DAxisFormatterPrivate14doPopulateCopyERS_
inline void QValue3DAxisFormatterPrivate::doPopulateCopy(QValue3DAxisFormatterPrivate &copy)
{
    copy.m_min = m_min;
    copy.m_max = m_max;
    copy.m_rangeNormalizer = m_rangeNormalizer;

    copy.m_gridPositions = m_gridPositions;
    copy.m_labelPositions = m_labelPositions;
    copy.m_subGridPositions = m_subGridPositions;
}

//  from ../qtdatavis3d/src/datavisualization/axis/qvalue3daxisformatter.cpp, line 381, as _ZN28QValue3DAxisFormatterPrivate14stringForValueEdRK7QString
inline QString QValue3DAxisFormatterPrivate::stringForValue(qreal value, const QString &format)
{
    if (m_previousLabelFormat.compare(format)) {
        // Format string different than the previous one used, reparse it
        m_labelFormatArray = format.toUtf8();
        m_previousLabelFormat = format;
        m_preparsedParamType = Utils::preParseFormat(format, m_formatPreStr, m_formatPostStr,
                                                     m_formatPrecision, m_formatSpec);
    }

    if (m_cLocaleInUse) {
        return Utils::formatLabelSprintf(m_labelFormatArray, m_preparsedParamType, value);
    } else {
        return Utils::formatLabelLocalized(m_preparsedParamType, value, m_locale, m_formatPreStr,
                                           m_formatPostStr, m_formatPrecision, m_formatSpec,
                                           m_labelFormatArray);
    }
}

//  from ../qtdatavis3d/src/datavisualization/axis/qvalue3daxisformatter.cpp, line 400, as _ZNK28QValue3DAxisFormatterPrivate10positionAtEf
inline float QValue3DAxisFormatterPrivate::positionAt(float value) const
{
    return ((value - m_min) / m_rangeNormalizer);
}

//  from ../qtdatavis3d/src/datavisualization/axis/qvalue3daxisformatter.cpp, line 405, as _ZNK28QValue3DAxisFormatterPrivate7valueAtEf
inline float QValue3DAxisFormatterPrivate::valueAt(float position) const
{
    return ((position * m_rangeNormalizer) + m_min);
}

//  from ../qtdatavis3d/src/datavisualization/axis/qvalue3daxisformatter.cpp, line 410, as _ZN28QValue3DAxisFormatterPrivate7setAxisEP12QValue3DAxis
inline void QValue3DAxisFormatterPrivate::setAxis(QValue3DAxis *axis)
{
    Q_ASSERT(axis);

    // These signals are all connected to markDirtyNoLabelChange slot, even though most of them
    // do require labels to be regenerated. This is because the label regeneration is triggered
    // elsewhere in these cases.
    connect(axis, &QValue3DAxis::segmentCountChanged,
            this, &QValue3DAxisFormatterPrivate::markDirtyNoLabelChange);
    connect(axis, &QValue3DAxis::subSegmentCountChanged,
            this, &QValue3DAxisFormatterPrivate::markDirtyNoLabelChange);
    connect(axis, &QValue3DAxis::labelFormatChanged,
            this, &QValue3DAxisFormatterPrivate::markDirtyNoLabelChange);
    connect(axis, &QAbstract3DAxis::rangeChanged,
            this, &QValue3DAxisFormatterPrivate::markDirtyNoLabelChange);

    m_axis = axis;
}

//  from ../qtdatavis3d/src/datavisualization/axis/qvalue3daxisformatter.cpp, line 429, as _ZN28QValue3DAxisFormatterPrivate9markDirtyEb
inline void QValue3DAxisFormatterPrivate::markDirty(bool labelsChange)
{
    m_needsRecalculate = true;
    if (m_axis) {
        if (labelsChange)
            m_axis->dptr()->emitLabelsChanged();
        if (m_axis && m_axis->orientation() != QAbstract3DAxis::AxisOrientationNone)
            emit m_axis->dptr()->formatterDirty();
    }
}
//  -----------------------------------------------------------------------

//  A QValue3DAxisFormatterPrivate that Python can take functions over in. Every QValue3DAxisFormatterPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQValue3DAxisFormatterPrivateCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQValue3DAxisFormatterPrivateCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQValue3DAxisFormatterPrivateCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQValue3DAxisFormatterPrivateCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQValue3DAxisFormatterPrivateCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQValue3DAxisFormatterPrivateCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQValue3DAxisFormatterPrivateCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQValue3DAxisFormatterPrivate : public QValue3DAxisFormatterPrivate {
public:
  using QValue3DAxisFormatterPrivate::QValue3DAxisFormatterPrivate;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQValue3DAxisFormatterPrivateCall0 call = reinterpret_cast<CuteQValue3DAxisFormatterPrivateCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQValue3DAxisFormatterPrivateCall1 call = reinterpret_cast<CuteQValue3DAxisFormatterPrivateCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQValue3DAxisFormatterPrivateCall2 call = reinterpret_cast<CuteQValue3DAxisFormatterPrivateCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQValue3DAxisFormatterPrivateCall3 call = reinterpret_cast<CuteQValue3DAxisFormatterPrivateCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQValue3DAxisFormatterPrivateCall4 call = reinterpret_cast<CuteQValue3DAxisFormatterPrivateCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQValue3DAxisFormatterPrivateCall5 call = reinterpret_cast<CuteQValue3DAxisFormatterPrivateCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQValue3DAxisFormatterPrivateCall6 call = reinterpret_cast<CuteQValue3DAxisFormatterPrivateCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QValue3DAxisFormatterPrivate::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QValue3DAxisFormatterPrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QValue3DAxisFormatterPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK28QValue3DAxisFormatterPrivate10metaObjectEv(
    const QValue3DAxisFormatterPrivate *self) {
  return self->metaObject();
}

//  void *QValue3DAxisFormatterPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN28QValue3DAxisFormatterPrivate11qt_metacastEPKc(
    QValue3DAxisFormatterPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QValue3DAxisFormatterPrivate::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN28QValue3DAxisFormatterPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QValue3DAxisFormatterPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QValue3DAxisFormatterPrivate::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN28QValue3DAxisFormatterPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QValue3DAxisFormatterPrivate::tr(s, c, n));
}

//  QValue3DAxisFormatterPrivate::QValue3DAxisFormatterPrivate(QValue3DAxisFo
//      rmatter *q)
extern "C" Q_DECL_EXPORT
QValue3DAxisFormatterPrivate *ritual_ZN28QValue3DAxisFormatterPrivateC1EP21QValue3DAxisFormatter(
    QValue3DAxisFormatter *q) {
  return new CuteQValue3DAxisFormatterPrivate(q);
}

//  QValue3DAxisFormatterPrivate::~QValue3DAxisFormatterPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QValue3DAxisFormatterPrivateD1Ev(
    QValue3DAxisFormatterPrivate *self) {
  delete self;
}

//  void QValue3DAxisFormatterPrivate::recalculate()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QValue3DAxisFormatterPrivate11recalculateEv(
    QValue3DAxisFormatterPrivate *self) {
  self->recalculate();
}

//  void QValue3DAxisFormatterPrivate::doRecalculate()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QValue3DAxisFormatterPrivate13doRecalculateEv(
    QValue3DAxisFormatterPrivate *self) {
  self->doRecalculate();
}

//  void QValue3DAxisFormatterPrivate::populateCopy(QValue3DAxisFormatter
//      &copy)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QValue3DAxisFormatterPrivate12populateCopyER21QValue3DAxisFormatter(
    QValue3DAxisFormatterPrivate *self,
    QValue3DAxisFormatter *copy) {
  self->populateCopy(*copy);
}

//  void
//      QValue3DAxisFormatterPrivate::doPopulateCopy(QValue3DAxisFormatterPri
//      vate &copy)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QValue3DAxisFormatterPrivate14doPopulateCopyERS_(
    QValue3DAxisFormatterPrivate *self,
    QValue3DAxisFormatterPrivate *copy) {
  self->doPopulateCopy(*copy);
}

//  QString QValue3DAxisFormatterPrivate::stringForValue(qreal value, const
//      QString &format)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN28QValue3DAxisFormatterPrivate14stringForValueEdRK7QString(
    QValue3DAxisFormatterPrivate *self,
    qreal value,
    const QString *format) {
  return new QString(self->stringForValue(value, *format));
}

//  float QValue3DAxisFormatterPrivate::positionAt(float value) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK28QValue3DAxisFormatterPrivate10positionAtEf(
    const QValue3DAxisFormatterPrivate *self,
    float value) {
  return self->positionAt(value);
}

//  float QValue3DAxisFormatterPrivate::valueAt(float position) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK28QValue3DAxisFormatterPrivate7valueAtEf(
    const QValue3DAxisFormatterPrivate *self,
    float position) {
  return self->valueAt(position);
}

//  void QValue3DAxisFormatterPrivate::setAxis(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QValue3DAxisFormatterPrivate7setAxisEP12QValue3DAxis(
    QValue3DAxisFormatterPrivate *self,
    QValue3DAxis *axis) {
  self->setAxis(axis);
}

//  void QValue3DAxisFormatterPrivate::markDirty(bool labelsChange)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QValue3DAxisFormatterPrivate9markDirtyEb(
    QValue3DAxisFormatterPrivate *self,
    bool labelsChange) {
  self->markDirty(labelsChange);
}

//  void QValue3DAxisFormatterPrivate::markDirtyNoLabelChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QValue3DAxisFormatterPrivate22markDirtyNoLabelChangeEv(
    QValue3DAxisFormatterPrivate *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QValue3DAxisFormatterPrivate")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "markDirtyNoLabelChange()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "markDirtyNoLabelChange()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  a Python function taken by a CuteQValue3DAxisFormatterPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QValue3DAxisFormatterPrivate(
    QValue3DAxisFormatterPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQValue3DAxisFormatterPrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QValue3DAxisFormatterPrivate, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QValue3DAxisFormatterPrivate() {
  return &QValue3DAxisFormatterPrivate::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlocale.h>
#include <QtCore/qlist.h>

//  reads the data member QValue3DAxisFormatter *
//      QValue3DAxisFormatterPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QValue3DAxisFormatter *ritual_get_28QValue3DAxisFormatterPrivate5q_ptr(
    QValue3DAxisFormatterPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QValue3DAxisFormatter *
//      QValue3DAxisFormatterPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate5q_ptr(
    QValue3DAxisFormatterPrivate *self,
    QValue3DAxisFormatter *value) {
  self->q_ptr = value;
}

//  reads the data member bool
//      QValue3DAxisFormatterPrivate::m_needsRecalculate
extern "C" Q_DECL_EXPORT
bool ritual_get_28QValue3DAxisFormatterPrivate18m_needsRecalculate(
    QValue3DAxisFormatterPrivate *self) {
  return self->m_needsRecalculate;
}

//  writes the data member bool
//      QValue3DAxisFormatterPrivate::m_needsRecalculate
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate18m_needsRecalculate(
    QValue3DAxisFormatterPrivate *self,
    bool value) {
  self->m_needsRecalculate = value;
}

//  reads the data member float QValue3DAxisFormatterPrivate::m_min
extern "C" Q_DECL_EXPORT
float ritual_get_28QValue3DAxisFormatterPrivate5m_min(
    QValue3DAxisFormatterPrivate *self) {
  return self->m_min;
}

//  writes the data member float QValue3DAxisFormatterPrivate::m_min
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate5m_min(
    QValue3DAxisFormatterPrivate *self,
    float value) {
  self->m_min = value;
}

//  reads the data member float QValue3DAxisFormatterPrivate::m_max
extern "C" Q_DECL_EXPORT
float ritual_get_28QValue3DAxisFormatterPrivate5m_max(
    QValue3DAxisFormatterPrivate *self) {
  return self->m_max;
}

//  writes the data member float QValue3DAxisFormatterPrivate::m_max
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate5m_max(
    QValue3DAxisFormatterPrivate *self,
    float value) {
  self->m_max = value;
}

//  reads the data member float
//      QValue3DAxisFormatterPrivate::m_rangeNormalizer
extern "C" Q_DECL_EXPORT
float ritual_get_28QValue3DAxisFormatterPrivate17m_rangeNormalizer(
    QValue3DAxisFormatterPrivate *self) {
  return self->m_rangeNormalizer;
}

//  writes the data member float
//      QValue3DAxisFormatterPrivate::m_rangeNormalizer
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate17m_rangeNormalizer(
    QValue3DAxisFormatterPrivate *self,
    float value) {
  self->m_rangeNormalizer = value;
}

//  reads the data member QList<float>
//      QValue3DAxisFormatterPrivate::m_gridPositions
extern "C" Q_DECL_EXPORT
QList<float> *ritual_get_28QValue3DAxisFormatterPrivate15m_gridPositions(
    QValue3DAxisFormatterPrivate *self) {
  return &self->m_gridPositions;
}

//  writes the data member QList<float>
//      QValue3DAxisFormatterPrivate::m_gridPositions
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate15m_gridPositions(
    QValue3DAxisFormatterPrivate *self,
    const QList<float> *value) {
  self->m_gridPositions = *value;
}

//  reads the data member QList<float>
//      QValue3DAxisFormatterPrivate::m_subGridPositions
extern "C" Q_DECL_EXPORT
QList<float> *ritual_get_28QValue3DAxisFormatterPrivate18m_subGridPositions(
    QValue3DAxisFormatterPrivate *self) {
  return &self->m_subGridPositions;
}

//  writes the data member QList<float>
//      QValue3DAxisFormatterPrivate::m_subGridPositions
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate18m_subGridPositions(
    QValue3DAxisFormatterPrivate *self,
    const QList<float> *value) {
  self->m_subGridPositions = *value;
}

//  reads the data member QList<float>
//      QValue3DAxisFormatterPrivate::m_labelPositions
extern "C" Q_DECL_EXPORT
QList<float> *ritual_get_28QValue3DAxisFormatterPrivate16m_labelPositions(
    QValue3DAxisFormatterPrivate *self) {
  return &self->m_labelPositions;
}

//  writes the data member QList<float>
//      QValue3DAxisFormatterPrivate::m_labelPositions
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate16m_labelPositions(
    QValue3DAxisFormatterPrivate *self,
    const QList<float> *value) {
  self->m_labelPositions = *value;
}

//  reads the data member QStringList
//      QValue3DAxisFormatterPrivate::m_labelStrings
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_28QValue3DAxisFormatterPrivate14m_labelStrings(
    QValue3DAxisFormatterPrivate *self) {
  return &self->m_labelStrings;
}

//  writes the data member QStringList
//      QValue3DAxisFormatterPrivate::m_labelStrings
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate14m_labelStrings(
    QValue3DAxisFormatterPrivate *self,
    const QList<QString> *value) {
  self->m_labelStrings = *value;
}

//  reads the data member QValue3DAxis * QValue3DAxisFormatterPrivate::m_axis
extern "C" Q_DECL_EXPORT
QValue3DAxis *ritual_get_28QValue3DAxisFormatterPrivate6m_axis(
    QValue3DAxisFormatterPrivate *self) {
  return self->m_axis;
}

//  writes the data member QValue3DAxis *
//      QValue3DAxisFormatterPrivate::m_axis
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate6m_axis(
    QValue3DAxisFormatterPrivate *self,
    QValue3DAxis *value) {
  self->m_axis = value;
}

//  reads the data member QString
//      QValue3DAxisFormatterPrivate::m_previousLabelFormat
extern "C" Q_DECL_EXPORT
QString *ritual_get_28QValue3DAxisFormatterPrivate21m_previousLabelFormat(
    QValue3DAxisFormatterPrivate *self) {
  return new QString(self->m_previousLabelFormat);
}

//  writes the data member QString
//      QValue3DAxisFormatterPrivate::m_previousLabelFormat
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate21m_previousLabelFormat(
    QValue3DAxisFormatterPrivate *self,
    const QString *value) {
  self->m_previousLabelFormat = *value;
}

//  reads the data member QByteArray
//      QValue3DAxisFormatterPrivate::m_labelFormatArray
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_28QValue3DAxisFormatterPrivate18m_labelFormatArray(
    QValue3DAxisFormatterPrivate *self) {
  return &self->m_labelFormatArray;
}

//  writes the data member QByteArray
//      QValue3DAxisFormatterPrivate::m_labelFormatArray
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate18m_labelFormatArray(
    QValue3DAxisFormatterPrivate *self,
    const QByteArray *value) {
  self->m_labelFormatArray = *value;
}

//  reads the data member Utils::ParamType
//      QValue3DAxisFormatterPrivate::m_preparsedParamType
extern "C" Q_DECL_EXPORT
Utils::ParamType ritual_get_28QValue3DAxisFormatterPrivate20m_preparsedParamType(
    QValue3DAxisFormatterPrivate *self) {
  return self->m_preparsedParamType;
}

//  writes the data member Utils::ParamType
//      QValue3DAxisFormatterPrivate::m_preparsedParamType
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate20m_preparsedParamType(
    QValue3DAxisFormatterPrivate *self,
    Utils::ParamType value) {
  self->m_preparsedParamType = value;
}

//  reads the data member bool QValue3DAxisFormatterPrivate::m_allowNegatives
extern "C" Q_DECL_EXPORT
bool ritual_get_28QValue3DAxisFormatterPrivate16m_allowNegatives(
    QValue3DAxisFormatterPrivate *self) {
  return self->m_allowNegatives;
}

//  writes the data member bool
//      QValue3DAxisFormatterPrivate::m_allowNegatives
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate16m_allowNegatives(
    QValue3DAxisFormatterPrivate *self,
    bool value) {
  self->m_allowNegatives = value;
}

//  reads the data member bool QValue3DAxisFormatterPrivate::m_allowZero
extern "C" Q_DECL_EXPORT
bool ritual_get_28QValue3DAxisFormatterPrivate11m_allowZero(
    QValue3DAxisFormatterPrivate *self) {
  return self->m_allowZero;
}

//  writes the data member bool QValue3DAxisFormatterPrivate::m_allowZero
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate11m_allowZero(
    QValue3DAxisFormatterPrivate *self,
    bool value) {
  self->m_allowZero = value;
}

//  reads the data member QLocale QValue3DAxisFormatterPrivate::m_locale
extern "C" Q_DECL_EXPORT
QLocale *ritual_get_28QValue3DAxisFormatterPrivate8m_locale(
    QValue3DAxisFormatterPrivate *self) {
  return &self->m_locale;
}

//  writes the data member QLocale QValue3DAxisFormatterPrivate::m_locale
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate8m_locale(
    QValue3DAxisFormatterPrivate *self,
    const QLocale *value) {
  self->m_locale = *value;
}

//  reads the data member QString
//      QValue3DAxisFormatterPrivate::m_formatPreStr
extern "C" Q_DECL_EXPORT
QString *ritual_get_28QValue3DAxisFormatterPrivate14m_formatPreStr(
    QValue3DAxisFormatterPrivate *self) {
  return new QString(self->m_formatPreStr);
}

//  writes the data member QString
//      QValue3DAxisFormatterPrivate::m_formatPreStr
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate14m_formatPreStr(
    QValue3DAxisFormatterPrivate *self,
    const QString *value) {
  self->m_formatPreStr = *value;
}

//  reads the data member QString
//      QValue3DAxisFormatterPrivate::m_formatPostStr
extern "C" Q_DECL_EXPORT
QString *ritual_get_28QValue3DAxisFormatterPrivate15m_formatPostStr(
    QValue3DAxisFormatterPrivate *self) {
  return new QString(self->m_formatPostStr);
}

//  writes the data member QString
//      QValue3DAxisFormatterPrivate::m_formatPostStr
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate15m_formatPostStr(
    QValue3DAxisFormatterPrivate *self,
    const QString *value) {
  self->m_formatPostStr = *value;
}

//  reads the data member int QValue3DAxisFormatterPrivate::m_formatPrecision
extern "C" Q_DECL_EXPORT
int ritual_get_28QValue3DAxisFormatterPrivate17m_formatPrecision(
    QValue3DAxisFormatterPrivate *self) {
  return self->m_formatPrecision;
}

//  writes the data member int
//      QValue3DAxisFormatterPrivate::m_formatPrecision
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate17m_formatPrecision(
    QValue3DAxisFormatterPrivate *self,
    int value) {
  self->m_formatPrecision = value;
}

//  reads the data member char QValue3DAxisFormatterPrivate::m_formatSpec
extern "C" Q_DECL_EXPORT
char ritual_get_28QValue3DAxisFormatterPrivate12m_formatSpec(
    QValue3DAxisFormatterPrivate *self) {
  return self->m_formatSpec;
}

//  writes the data member char QValue3DAxisFormatterPrivate::m_formatSpec
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate12m_formatSpec(
    QValue3DAxisFormatterPrivate *self,
    char value) {
  self->m_formatSpec = value;
}

//  reads the data member bool QValue3DAxisFormatterPrivate::m_cLocaleInUse
extern "C" Q_DECL_EXPORT
bool ritual_get_28QValue3DAxisFormatterPrivate14m_cLocaleInUse(
    QValue3DAxisFormatterPrivate *self) {
  return self->m_cLocaleInUse;
}

//  writes the data member bool QValue3DAxisFormatterPrivate::m_cLocaleInUse
extern "C" Q_DECL_EXPORT
void ritual_set_28QValue3DAxisFormatterPrivate14m_cLocaleInUse(
    QValue3DAxisFormatterPrivate *self,
    bool value) {
  self->m_cLocaleInUse = value;
}
