//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/qcustom3dlabel_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-26: moc's output for 'QCustom3DLabelPrivate' is
//  pasted in, cut from what the moc of Qt 6.12.0 writes for its header: Qt's
//  library keeps it to itself; added are 1 rituals that lean on what moc
//  writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again.
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/qcustom3dlabel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#include <QtDataVisualization/private/qcustom3dlabel_p.h>
#include <QtDataVisualization/private/utils_p.h>
#include <QtDataVisualization/private/qcustom3ditem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from QtDataVisualization__QCustom3DLabelPrivate.cpp, line 1, as moc:QCustom3DLabelPrivate
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN21QCustom3DLabelPrivateE_t {};
} // unnamed namespace

template <> constexpr inline auto QCustom3DLabelPrivate::qt_create_metaobjectdata<qt_meta_tag_ZN21QCustom3DLabelPrivateE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QCustom3DLabelPrivate"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QCustom3DLabelPrivate, qt_meta_tag_ZN21QCustom3DLabelPrivateE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QCustom3DLabelPrivate::staticMetaObject = { {
    QMetaObject::SuperData::link<QCustom3DItemPrivate::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN21QCustom3DLabelPrivateE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN21QCustom3DLabelPrivateE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN21QCustom3DLabelPrivateE_t>.metaTypes,
    nullptr
} };

void QCustom3DLabelPrivate::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QCustom3DLabelPrivate *>(_o);
    (void)_t;
    (void)_c;
    (void)_id;
    (void)_a;
}

const QMetaObject *QCustom3DLabelPrivate::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QCustom3DLabelPrivate::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN21QCustom3DLabelPrivateE_t>.strings))
        return static_cast<void*>(this);
    return QCustom3DItemPrivate::qt_metacast(_clname);
}

int QCustom3DLabelPrivate::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QCustom3DItemPrivate::qt_metacall(_c, _id, _a);
    return _id;
}
QT_WARNING_POP

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3dlabel.cpp, line 327, as _ZN21QCustom3DLabelPrivateD0Ev
inline QCustom3DLabelPrivate::~QCustom3DLabelPrivate()
{
}

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3ditem.cpp, line 460, as _ZN20QCustom3DItemPrivateC2EP13QCustom3DItem
inline QCustom3DItemPrivate::QCustom3DItemPrivate(QCustom3DItem *q) :
    q_ptr(q),
    m_textureImage(QImage(1, 1, QImage::Format_ARGB32)),
    m_position(QVector3D(0.0f, 0.0f, 0.0f)),
    m_positionAbsolute(false),
    m_scaling(QVector3D(0.1f, 0.1f, 0.1f)),
    m_scalingAbsolute(true),
    m_rotation(identityQuaternion),
    m_visible(true),
    m_shadowCasting(true),
    m_isLabelItem(false),
    m_isVolumeItem(false)
{
}

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3ditem.cpp, line 493, as _ZN20QCustom3DItemPrivateD2Ev
inline QCustom3DItemPrivate::~QCustom3DItemPrivate()
{
}

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3ditem.cpp, line 475, as _ZN20QCustom3DItemPrivateC2EP13QCustom3DItemRK7QStringRK9QVector3DS7_RK11QQuaternion
inline QCustom3DItemPrivate::QCustom3DItemPrivate(QCustom3DItem *q, const QString &meshFile,
                                           const QVector3D &position, const QVector3D &scaling,
                                           const QQuaternion &rotation) :
    q_ptr(q),
    m_textureImage(QImage(1, 1, QImage::Format_ARGB32)),
    m_meshFile(meshFile),
    m_position(position),
    m_positionAbsolute(false),
    m_scaling(scaling),
    m_scalingAbsolute(true),
    m_rotation(rotation),
    m_visible(true),
    m_shadowCasting(true),
    m_isLabelItem(false),
    m_isVolumeItem(false)
{
}

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3ditem.cpp, line 508, as _ZN20QCustom3DItemPrivate14resetDirtyBitsEv
inline void QCustom3DItemPrivate::resetDirtyBits()
{
    m_dirtyBits.textureDirty = false;
    m_dirtyBits.meshDirty = false;
    m_dirtyBits.positionDirty = false;
    m_dirtyBits.scalingDirty = false;
    m_dirtyBits.rotationDirty = false;
    m_dirtyBits.visibleDirty = false;
    m_dirtyBits.shadowCastingDirty = false;
}

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3dlabel.cpp, line 331, as _ZN21QCustom3DLabelPrivate14resetDirtyBitsEv
inline void QCustom3DLabelPrivate::resetDirtyBits()
{
    QCustom3DItemPrivate::resetDirtyBits();
    m_facingCameraDirty = false;
}
//  -----------------------------------------------------------------------

//  A QCustom3DLabelPrivate that Python can take functions over in. Every QCustom3DLabelPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCustom3DLabelPrivateCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCustom3DLabelPrivateCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCustom3DLabelPrivateCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCustom3DLabelPrivateCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCustom3DLabelPrivateCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCustom3DLabelPrivateCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCustom3DLabelPrivateCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQCustom3DLabelPrivate : public QCustom3DLabelPrivate {
public:
  using QCustom3DLabelPrivate::QCustom3DLabelPrivate;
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
      CuteQCustom3DLabelPrivateCall0 call = reinterpret_cast<CuteQCustom3DLabelPrivateCall0>(taken[0]);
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
      CuteQCustom3DLabelPrivateCall1 call = reinterpret_cast<CuteQCustom3DLabelPrivateCall1>(taken[1]);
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
      CuteQCustom3DLabelPrivateCall2 call = reinterpret_cast<CuteQCustom3DLabelPrivateCall2>(taken[2]);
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
      CuteQCustom3DLabelPrivateCall3 call = reinterpret_cast<CuteQCustom3DLabelPrivateCall3>(taken[3]);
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
      CuteQCustom3DLabelPrivateCall4 call = reinterpret_cast<CuteQCustom3DLabelPrivateCall4>(taken[4]);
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
      CuteQCustom3DLabelPrivateCall5 call = reinterpret_cast<CuteQCustom3DLabelPrivateCall5>(taken[5]);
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
      CuteQCustom3DLabelPrivateCall6 call = reinterpret_cast<CuteQCustom3DLabelPrivateCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QCustom3DLabelPrivate::metaObject();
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
    return QCustom3DLabelPrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QCustom3DLabelPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QCustom3DLabelPrivate10metaObjectEv(
    const QCustom3DLabelPrivate *self) {
  return self->metaObject();
}

//  void *QCustom3DLabelPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QCustom3DLabelPrivate11qt_metacastEPKc(
    QCustom3DLabelPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QCustom3DLabelPrivate::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QCustom3DLabelPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QCustom3DLabelPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QCustom3DLabelPrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QCustom3DLabelPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QCustom3DLabelPrivate::tr(s, c, n));
}

//  QCustom3DLabelPrivate::~QCustom3DLabelPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCustom3DLabelPrivateD1Ev(QCustom3DLabelPrivate *self) {
  delete self;
}

//  void QCustom3DLabelPrivate::resetDirtyBits()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCustom3DLabelPrivate14resetDirtyBitsEv(
    QCustom3DLabelPrivate *self) {
  self->resetDirtyBits();
}

//  a Python function taken by a CuteQCustom3DLabelPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCustom3DLabelPrivate(
    QCustom3DLabelPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCustom3DLabelPrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QCustom3DLabelPrivate, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QCustom3DLabelPrivate() {
  return &QCustom3DLabelPrivate::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qfont.h>
#include <QtGui/qcolor.h>

//  reads the data member QString QCustom3DLabelPrivate::m_text
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QCustom3DLabelPrivate6m_text(
    QCustom3DLabelPrivate *self) {
  return new QString(self->m_text);
}

//  writes the data member QString QCustom3DLabelPrivate::m_text
extern "C" Q_DECL_EXPORT
void ritual_set_21QCustom3DLabelPrivate6m_text(
    QCustom3DLabelPrivate *self,
    const QString *value) {
  self->m_text = *value;
}

//  reads the data member QFont QCustom3DLabelPrivate::m_font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_21QCustom3DLabelPrivate6m_font(
    QCustom3DLabelPrivate *self) {
  return &self->m_font;
}

//  writes the data member QFont QCustom3DLabelPrivate::m_font
extern "C" Q_DECL_EXPORT
void ritual_set_21QCustom3DLabelPrivate6m_font(
    QCustom3DLabelPrivate *self,
    const QFont *value) {
  self->m_font = *value;
}

//  reads the data member QColor QCustom3DLabelPrivate::m_bgrColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_21QCustom3DLabelPrivate10m_bgrColor(
    QCustom3DLabelPrivate *self) {
  return &self->m_bgrColor;
}

//  writes the data member QColor QCustom3DLabelPrivate::m_bgrColor
extern "C" Q_DECL_EXPORT
void ritual_set_21QCustom3DLabelPrivate10m_bgrColor(
    QCustom3DLabelPrivate *self,
    const QColor *value) {
  self->m_bgrColor = *value;
}

//  reads the data member QColor QCustom3DLabelPrivate::m_txtColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_21QCustom3DLabelPrivate10m_txtColor(
    QCustom3DLabelPrivate *self) {
  return &self->m_txtColor;
}

//  writes the data member QColor QCustom3DLabelPrivate::m_txtColor
extern "C" Q_DECL_EXPORT
void ritual_set_21QCustom3DLabelPrivate10m_txtColor(
    QCustom3DLabelPrivate *self,
    const QColor *value) {
  self->m_txtColor = *value;
}

//  reads the data member bool QCustom3DLabelPrivate::m_background
extern "C" Q_DECL_EXPORT
bool ritual_get_21QCustom3DLabelPrivate12m_background(
    QCustom3DLabelPrivate *self) {
  return self->m_background;
}

//  writes the data member bool QCustom3DLabelPrivate::m_background
extern "C" Q_DECL_EXPORT
void ritual_set_21QCustom3DLabelPrivate12m_background(
    QCustom3DLabelPrivate *self,
    bool value) {
  self->m_background = value;
}

//  reads the data member bool QCustom3DLabelPrivate::m_borders
extern "C" Q_DECL_EXPORT
bool ritual_get_21QCustom3DLabelPrivate9m_borders(
    QCustom3DLabelPrivate *self) {
  return self->m_borders;
}

//  writes the data member bool QCustom3DLabelPrivate::m_borders
extern "C" Q_DECL_EXPORT
void ritual_set_21QCustom3DLabelPrivate9m_borders(
    QCustom3DLabelPrivate *self,
    bool value) {
  self->m_borders = value;
}

//  reads the data member bool QCustom3DLabelPrivate::m_facingCamera
extern "C" Q_DECL_EXPORT
bool ritual_get_21QCustom3DLabelPrivate14m_facingCamera(
    QCustom3DLabelPrivate *self) {
  return self->m_facingCamera;
}

//  writes the data member bool QCustom3DLabelPrivate::m_facingCamera
extern "C" Q_DECL_EXPORT
void ritual_set_21QCustom3DLabelPrivate14m_facingCamera(
    QCustom3DLabelPrivate *self,
    bool value) {
  self->m_facingCamera = value;
}

//  reads the data member bool QCustom3DLabelPrivate::m_customVisuals
extern "C" Q_DECL_EXPORT
bool ritual_get_21QCustom3DLabelPrivate15m_customVisuals(
    QCustom3DLabelPrivate *self) {
  return self->m_customVisuals;
}

//  writes the data member bool QCustom3DLabelPrivate::m_customVisuals
extern "C" Q_DECL_EXPORT
void ritual_set_21QCustom3DLabelPrivate15m_customVisuals(
    QCustom3DLabelPrivate *self,
    bool value) {
  self->m_customVisuals = value;
}

//  reads the data member bool QCustom3DLabelPrivate::m_facingCameraDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_21QCustom3DLabelPrivate19m_facingCameraDirty(
    QCustom3DLabelPrivate *self) {
  return self->m_facingCameraDirty;
}

//  writes the data member bool QCustom3DLabelPrivate::m_facingCameraDirty
extern "C" Q_DECL_EXPORT
void ritual_set_21QCustom3DLabelPrivate19m_facingCameraDirty(
    QCustom3DLabelPrivate *self,
    bool value) {
  self->m_facingCameraDirty = value;
}
