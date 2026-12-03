//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/qscatterdataproxy_p.h, Qt
//  6.12.0.
//  Edited by hand on 2026-11-26: moc's output for 'QScatterDataProxyPrivate'
//  is pasted in, cut from what the moc of Qt 6.12.0 writes for its header:
//  Qt's library keeps it to itself; added are 2 rituals that lean on what
//  moc writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again.
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/qscatterdataproxy_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtDataVisualization/qscatterdataitem.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#include <QtDataVisualization/private/qscatterdataproxy_p.h>
#include <QtDataVisualization/private/qscatter3dseries_p.h>
#include <QtDataVisualization/private/qabstract3daxis_p.h>
#include <QtDataVisualization/private/qabstractdataproxy_p.h>
#include <QtDataVisualization/private/qabstract3dseries_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from QtDataVisualization__QScatterDataProxyPrivate.cpp, line 1, as moc:QScatterDataProxyPrivate
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN24QScatterDataProxyPrivateE_t {};
} // unnamed namespace

template <> constexpr inline auto QScatterDataProxyPrivate::qt_create_metaobjectdata<qt_meta_tag_ZN24QScatterDataProxyPrivateE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QScatterDataProxyPrivate"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QScatterDataProxyPrivate, qt_meta_tag_ZN24QScatterDataProxyPrivateE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QScatterDataProxyPrivate::staticMetaObject = { {
    QMetaObject::SuperData::link<QAbstractDataProxyPrivate::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN24QScatterDataProxyPrivateE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN24QScatterDataProxyPrivateE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN24QScatterDataProxyPrivateE_t>.metaTypes,
    nullptr
} };

void QScatterDataProxyPrivate::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QScatterDataProxyPrivate *>(_o);
    (void)_t;
    (void)_c;
    (void)_id;
    (void)_a;
}

const QMetaObject *QScatterDataProxyPrivate::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QScatterDataProxyPrivate::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN24QScatterDataProxyPrivateE_t>.strings))
        return static_cast<void*>(this);
    return QAbstractDataProxyPrivate::qt_metacast(_clname);
}

int QScatterDataProxyPrivate::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QAbstractDataProxyPrivate::qt_metacall(_c, _id, _a);
    return _id;
}
QT_WARNING_POP

//  from ../qtdatavis3d/src/datavisualization/data/qscatterdataproxy.cpp, line 416, as _ZN24QScatterDataProxyPrivate9setSeriesEP17QAbstract3DSeries
inline void QScatterDataProxyPrivate::setSeries(QAbstract3DSeries *series)
{
    QAbstractDataProxyPrivate::setSeries(series);
    QScatter3DSeries *scatterSeries = static_cast<QScatter3DSeries *>(series);
    emit qptr()->seriesChanged(scatterSeries);
}

//  from ../qtdatavis3d/src/datavisualization/data/qscatterdataproxy.cpp, line 287, as _ZN24QScatterDataProxyPrivateD0Ev
inline QScatterDataProxyPrivate::~QScatterDataProxyPrivate()
{
    m_dataArray->clear();
    delete m_dataArray;
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstractdataproxy.cpp, line 84, as _ZN25QAbstractDataProxyPrivateC2EP18QAbstractDataProxyNS0_8DataTypeE
inline QAbstractDataProxyPrivate::QAbstractDataProxyPrivate(QAbstractDataProxy *q,
                                                     QAbstractDataProxy::DataType type)
    : QObject(0),
      q_ptr(q),
      m_type(type),
      m_series(0)
{
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstractdataproxy.cpp, line 93, as _ZN25QAbstractDataProxyPrivateD2Ev
inline QAbstractDataProxyPrivate::~QAbstractDataProxyPrivate()
{
}

//  from ../qtdatavis3d/src/datavisualization/data/qabstractdataproxy.cpp, line 97, as _ZN25QAbstractDataProxyPrivate9setSeriesEP17QAbstract3DSeries
inline void QAbstractDataProxyPrivate::setSeries(QAbstract3DSeries *series)
{
    q_ptr->setParent(series);
    m_series = series;
}

//  from ../qtdatavis3d/src/datavisualization/data/qscatterdataproxy.cpp, line 281, as _ZN24QScatterDataProxyPrivateC1EP17QScatterDataProxy
inline QScatterDataProxyPrivate::QScatterDataProxyPrivate(QScatterDataProxy *q)
    : QAbstractDataProxyPrivate(q, QAbstractDataProxy::DataTypeScatter),
      m_dataArray(new QScatterDataArray)
{
}

//  from ../qtdatavis3d/src/datavisualization/data/qscatterdataproxy.cpp, line 293, as _ZN24QScatterDataProxyPrivate10resetArrayEP5QListI16QScatterDataItemE
inline void QScatterDataProxyPrivate::resetArray(QScatterDataArray *newArray)
{
    if (!newArray)
        newArray = new QScatterDataArray;

    if (newArray != m_dataArray) {
        m_dataArray->clear();
        delete m_dataArray;
        m_dataArray = newArray;
    }
}

//  from ../qtdatavis3d/src/datavisualization/data/qscatterdataproxy.cpp, line 305, as _ZN24QScatterDataProxyPrivate7setItemEiRK16QScatterDataItem
inline void QScatterDataProxyPrivate::setItem(int index, const QScatterDataItem &item)
{
    Q_ASSERT(index >= 0 && index < m_dataArray->size());
    (*m_dataArray)[index] = item;
}

//  from ../qtdatavis3d/src/datavisualization/data/qscatterdataproxy.cpp, line 311, as _ZN24QScatterDataProxyPrivate8setItemsEiRK5QListI16QScatterDataItemE
inline void QScatterDataProxyPrivate::setItems(int index, const QScatterDataArray &items)
{
    Q_ASSERT(index >= 0 && (index + items.size()) <= m_dataArray->size());
    for (int i = 0; i < items.size(); i++)
        (*m_dataArray)[index++] = items[i];
}

//  from ../qtdatavis3d/src/datavisualization/data/qscatterdataproxy.cpp, line 318, as _ZN24QScatterDataProxyPrivate7addItemERK16QScatterDataItem
inline int QScatterDataProxyPrivate::addItem(const QScatterDataItem &item)
{
    int currentSize = m_dataArray->size();
    m_dataArray->append(item);
    return currentSize;
}

//  from ../qtdatavis3d/src/datavisualization/data/qscatterdataproxy.cpp, line 325, as _ZN24QScatterDataProxyPrivate8addItemsERK5QListI16QScatterDataItemE
inline int QScatterDataProxyPrivate::addItems(const QScatterDataArray &items)
{
    int currentSize = m_dataArray->size();
    (*m_dataArray) += items;
    return currentSize;
}

//  from ../qtdatavis3d/src/datavisualization/data/qscatterdataproxy.cpp, line 332, as _ZN24QScatterDataProxyPrivate10insertItemEiRK16QScatterDataItem
inline void QScatterDataProxyPrivate::insertItem(int index, const QScatterDataItem &item)
{
    Q_ASSERT(index >= 0 && index <= m_dataArray->size());
    m_dataArray->insert(index, item);
}

//  from ../qtdatavis3d/src/datavisualization/data/qscatterdataproxy.cpp, line 338, as _ZN24QScatterDataProxyPrivate11insertItemsEiRK5QListI16QScatterDataItemE
inline void QScatterDataProxyPrivate::insertItems(int index, const QScatterDataArray &items)
{
    Q_ASSERT(index >= 0 && index <= m_dataArray->size());
    for (int i = 0; i < items.size(); i++)
        m_dataArray->insert(index++, items.at(i));
}

//  from ../qtdatavis3d/src/datavisualization/data/qscatterdataproxy.cpp, line 345, as _ZN24QScatterDataProxyPrivate11removeItemsEii
inline void QScatterDataProxyPrivate::removeItems(int index, int removeCount)
{
    Q_ASSERT(index >= 0);
    int maxRemoveCount = m_dataArray->size() - index;
    removeCount = qMin(removeCount, maxRemoveCount);
    m_dataArray->remove(index, removeCount);
}

//  from ../qtdatavis3d/src/datavisualization/data/qscatterdataproxy.cpp, line 353, as _ZNK24QScatterDataProxyPrivate11limitValuesER9QVector3DS1_P15QAbstract3DAxisS3_S3_
inline void QScatterDataProxyPrivate::limitValues(QVector3D &minValues, QVector3D &maxValues,
                                           QAbstract3DAxis *axisX, QAbstract3DAxis *axisY,
                                           QAbstract3DAxis *axisZ) const
{
    if (m_dataArray->isEmpty())
        return;

    const QVector3D &firstPos = m_dataArray->at(0).position();

    float minX = firstPos.x();
    float maxX = minX;
    float minY = firstPos.y();
    float maxY = minY;
    float minZ = firstPos.z();
    float maxZ = minZ;

    if (m_dataArray->size() > 1) {
        for (int i = 1; i < m_dataArray->size(); i++) {
            const QVector3D &pos = m_dataArray->at(i).position();

            float value = pos.x();
            if (qIsNaN(value) || qIsInf(value))
                continue;
            if (isValidValue(minX, value, axisX))
                minX = value;
            if (maxX < value)
                maxX = value;

            value = pos.y();
            if (qIsNaN(value) || qIsInf(value))
                continue;
            if (isValidValue(minY, value, axisY))
                minY = value;
            if (maxY < value)
                maxY = value;

            value = pos.z();
            if (qIsNaN(value) || qIsInf(value))
                continue;
            if (isValidValue(minZ, value, axisZ))
                minZ = value;
            if (maxZ < value)
                maxZ = value;
        }
    }

    minValues.setX(minX);
    minValues.setY(minY);
    minValues.setZ(minZ);

    maxValues.setX(maxX);
    maxValues.setY(maxY);
    maxValues.setZ(maxZ);
}

//  from ../qtdatavis3d/src/datavisualization/data/qscatterdataproxy.cpp, line 408, as _ZNK24QScatterDataProxyPrivate12isValidValueEffP15QAbstract3DAxis
inline bool QScatterDataProxyPrivate::isValidValue(float axisValue, float value,
                                            QAbstract3DAxis *axis) const
{
    return (axisValue > value && (value > 0.0f
                                  || (value == 0.0f && axis->d_ptr->allowZero())
                                  || (value < 0.0f && axis->d_ptr->allowNegatives())));
}

//  from ../qtdatavis3d/src/datavisualization/data/qscatterdataproxy.cpp, line 423, as _ZN24QScatterDataProxyPrivate4qptrEv
inline QScatterDataProxy *QScatterDataProxyPrivate::qptr()
{
    return static_cast<QScatterDataProxy *>(q_ptr);
}
//  -----------------------------------------------------------------------

//  A QScatterDataProxyPrivate that Python can take functions over in. Every QScatterDataProxyPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQScatterDataProxyPrivateCall0)(const void *, QAbstract3DSeries *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQScatterDataProxyPrivateCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQScatterDataProxyPrivateCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScatterDataProxyPrivateCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScatterDataProxyPrivateCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScatterDataProxyPrivateCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScatterDataProxyPrivateCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScatterDataProxyPrivateCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQScatterDataProxyPrivate : public QScatterDataProxyPrivate {
public:
  using QScatterDataProxyPrivate::QScatterDataProxyPrivate;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN25QAbstractDataProxyPrivate9setSeriesEP17QAbstract3DSeries")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QScatterDataProxyPrivate::setSeries(QAbstract3DSeries *series)
  void setSeries(QAbstract3DSeries *series) override {
    if (taken[0]) {
      int handled = 0;
      CuteQScatterDataProxyPrivateCall0 call = reinterpret_cast<CuteQScatterDataProxyPrivateCall0>(taken[0]);
      call(this, series, &handled);
      if (handled) return;
    }
    QScatterDataProxyPrivate::setSeries(series);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQScatterDataProxyPrivateCall1 call = reinterpret_cast<CuteQScatterDataProxyPrivateCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQScatterDataProxyPrivateCall2 call = reinterpret_cast<CuteQScatterDataProxyPrivateCall2>(taken[2]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQScatterDataProxyPrivateCall3 call = reinterpret_cast<CuteQScatterDataProxyPrivateCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQScatterDataProxyPrivateCall4 call = reinterpret_cast<CuteQScatterDataProxyPrivateCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQScatterDataProxyPrivateCall5 call = reinterpret_cast<CuteQScatterDataProxyPrivateCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQScatterDataProxyPrivateCall6 call = reinterpret_cast<CuteQScatterDataProxyPrivateCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQScatterDataProxyPrivateCall7 call = reinterpret_cast<CuteQScatterDataProxyPrivateCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QScatterDataProxyPrivate::metaObject();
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
    return QScatterDataProxyPrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QScatterDataProxyPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QScatterDataProxyPrivate10metaObjectEv(
    const QScatterDataProxyPrivate *self) {
  return self->metaObject();
}

//  void *QScatterDataProxyPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QScatterDataProxyPrivate11qt_metacastEPKc(
    QScatterDataProxyPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QScatterDataProxyPrivate::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QScatterDataProxyPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QScatterDataProxyPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QScatterDataProxyPrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QScatterDataProxyPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QScatterDataProxyPrivate::tr(s, c, n));
}

//  QScatterDataProxyPrivate::QScatterDataProxyPrivate(QScatterDataProxy *q)
extern "C" Q_DECL_EXPORT
QScatterDataProxyPrivate *ritual_ZN24QScatterDataProxyPrivateC1EP17QScatterDataProxy(
    QScatterDataProxy *q) {
  return new CuteQScatterDataProxyPrivate(q);
}

//  QScatterDataProxyPrivate::~QScatterDataProxyPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QScatterDataProxyPrivateD1Ev(
    QScatterDataProxyPrivate *self) {
  delete self;
}

//  void QScatterDataProxyPrivate::resetArray(QScatterDataArray *newArray)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QScatterDataProxyPrivate10resetArrayEP5QListI16QScatterDataItemE(
    QScatterDataProxyPrivate *self,
    QScatterDataArray *newArray) {
  self->resetArray(newArray);
}

//  void QScatterDataProxyPrivate::setItem(int index, const QScatterDataItem
//      &item)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QScatterDataProxyPrivate7setItemEiRK16QScatterDataItem(
    QScatterDataProxyPrivate *self,
    int index,
    const QScatterDataItem *item) {
  self->setItem(index, *item);
}

//  void QScatterDataProxyPrivate::setItems(int index, const
//      QScatterDataArray &items)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QScatterDataProxyPrivate8setItemsEiRK5QListI16QScatterDataItemE(
    QScatterDataProxyPrivate *self,
    int index,
    const QList<QScatterDataItem> *items) {
  self->setItems(index, *items);
}

//  int QScatterDataProxyPrivate::addItem(const QScatterDataItem &item)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QScatterDataProxyPrivate7addItemERK16QScatterDataItem(
    QScatterDataProxyPrivate *self,
    const QScatterDataItem *item) {
  return self->addItem(*item);
}

//  int QScatterDataProxyPrivate::addItems(const QScatterDataArray &items)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QScatterDataProxyPrivate8addItemsERK5QListI16QScatterDataItemE(
    QScatterDataProxyPrivate *self,
    const QList<QScatterDataItem> *items) {
  return self->addItems(*items);
}

//  void QScatterDataProxyPrivate::insertItem(int index, const
//      QScatterDataItem &item)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QScatterDataProxyPrivate10insertItemEiRK16QScatterDataItem(
    QScatterDataProxyPrivate *self,
    int index,
    const QScatterDataItem *item) {
  self->insertItem(index, *item);
}

//  void QScatterDataProxyPrivate::insertItems(int index, const
//      QScatterDataArray &items)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QScatterDataProxyPrivate11insertItemsEiRK5QListI16QScatterDataItemE(
    QScatterDataProxyPrivate *self,
    int index,
    const QList<QScatterDataItem> *items) {
  self->insertItems(index, *items);
}

//  void QScatterDataProxyPrivate::removeItems(int index, int removeCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QScatterDataProxyPrivate11removeItemsEii(
    QScatterDataProxyPrivate *self,
    int index,
    int removeCount) {
  self->removeItems(index, removeCount);
}

//  void QScatterDataProxyPrivate::limitValues(QVector3D &minValues,
//      QVector3D &maxValues, QAbstract3DAxis *axisX, QAbstract3DAxis *axisY,
//      QAbstract3DAxis *axisZ) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK24QScatterDataProxyPrivate11limitValuesER9QVector3DS1_P15QAbstract3DAxisS3_S3_(
    const QScatterDataProxyPrivate *self,
    QVector3D *minValues,
    QVector3D *maxValues,
    QAbstract3DAxis *axisX,
    QAbstract3DAxis *axisY,
    QAbstract3DAxis *axisZ) {
  self->limitValues(*minValues, *maxValues, axisX, axisY, axisZ);
}

//  bool QScatterDataProxyPrivate::isValidValue(float axisValue, float value,
//      QAbstract3DAxis *axis) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QScatterDataProxyPrivate12isValidValueEffP15QAbstract3DAxis(
    const QScatterDataProxyPrivate *self,
    float axisValue,
    float value,
    QAbstract3DAxis *axis) {
  return self->isValidValue(axisValue, value, axis);
}

//  void QScatterDataProxyPrivate::setSeries(QAbstract3DSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QScatterDataProxyPrivate9setSeriesEP17QAbstract3DSeries(
    QScatterDataProxyPrivate *self,
    QAbstract3DSeries *series) {
  self->setSeries(series);
}

//  QScatterDataProxy *QScatterDataProxyPrivate::qptr()
extern "C" Q_DECL_EXPORT
QScatterDataProxy *ritual_ZN24QScatterDataProxyPrivate4qptrEv(
    QScatterDataProxyPrivate *self) {
  return self->qptr();
}

//  a Python function taken by a CuteQScatterDataProxyPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QScatterDataProxyPrivate(
    QScatterDataProxyPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQScatterDataProxyPrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QScatterDataProxyPrivate, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QScatterDataProxyPrivate() {
  return &QScatterDataProxyPrivate::staticMetaObject;
}

//  void QScatterDataProxyPrivate::setSeries(QAbstract3DSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QScatterDataProxyPrivate9setSeriesEP17QAbstract3DSeries(
    QScatterDataProxyPrivate *self,
    QAbstract3DSeries *series) {
  self->QScatterDataProxyPrivate::setSeries(series);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QScatterDataArray *
//      QScatterDataProxyPrivate::m_dataArray
extern "C" Q_DECL_EXPORT
QScatterDataArray *ritual_get_24QScatterDataProxyPrivate11m_dataArray(
    QScatterDataProxyPrivate *self) {
  return self->m_dataArray;
}

//  writes the data member QScatterDataArray *
//      QScatterDataProxyPrivate::m_dataArray
extern "C" Q_DECL_EXPORT
void ritual_set_24QScatterDataProxyPrivate11m_dataArray(
    QScatterDataProxyPrivate *self,
    QScatterDataArray *value) {
  self->m_dataArray = value;
}
