//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgrhiatlastexture_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-26: moc's output for
//  'QSGRhiAtlasTexture::Manager' is pasted in, cut from what the moc of Qt
//  6.12.0 writes for its header: Qt's library keeps it to itself; added are
//  1 rituals that lean on what moc writes for a class of the part Qt keeps
//  to itself, whose ritual file carries moc's output, drafted by a copy of
//  the generator that lets those names through. A copy of a meta-object is a
//  second one: 'qobject_cast' between it and Qt's own does not match. Kept
//  as it is when the generator runs again.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qsgrhiatlastexture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#include <QtQuick/private/qsgrhiatlastexture_p.h>
#include <QtCore/QVarLengthArray>
#include <QtCore/QElapsedTimer>
#include <QtCore/QtMath>
#include <QtGui/QWindow>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtQuick/private/qsgdefaultrendercontext_p.h>
#include <QtQuick/private/qsgtexture_p.h>
#include <QtQuick/private/qsgcompressedtexture_p.h>
#include <QtQuick/private/qsgcompressedatlastexture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from QtQuick__QSGRhiAtlasTexture_Manager.cpp, line 1, as moc:QSGRhiAtlasTexture::Manager
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN18QSGRhiAtlasTexture7ManagerE_t {};
} // unnamed namespace

template <> constexpr inline auto QSGRhiAtlasTexture::Manager::qt_create_metaobjectdata<qt_meta_tag_ZN18QSGRhiAtlasTexture7ManagerE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QSGRhiAtlasTexture::Manager"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<Manager, qt_meta_tag_ZN18QSGRhiAtlasTexture7ManagerE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QSGRhiAtlasTexture::Manager::staticMetaObject = { {
    QMetaObject::SuperData::link<QObject::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN18QSGRhiAtlasTexture7ManagerE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN18QSGRhiAtlasTexture7ManagerE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN18QSGRhiAtlasTexture7ManagerE_t>.metaTypes,
    nullptr
} };

void QSGRhiAtlasTexture::Manager::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<Manager *>(_o);
    (void)_t;
    (void)_c;
    (void)_id;
    (void)_a;
}

const QMetaObject *QSGRhiAtlasTexture::Manager::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QSGRhiAtlasTexture::Manager::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN18QSGRhiAtlasTexture7ManagerE_t>.strings))
        return static_cast<void*>(this);
    return QObject::qt_metacast(_clname);
}

int QSGRhiAtlasTexture::Manager::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QObject::qt_metacall(_c, _id, _a);
    return _id;
}
QT_WARNING_POP

//  from ../qtdeclarative/src/quick/scenegraph/util/qsgrhiatlastexture.cpp, line 189, as _ZN18QSGRhiAtlasTexture5Atlas6createERK6QImage
namespace QSGRhiAtlasTexture {
inline Texture *Atlas::create(const QImage &image)
{
    // No need to lock, as manager already locked it.
    QRect rect = m_allocator.allocate(QSize(image.width() + 2, image.height() + 2));
    if (rect.width() > 0 && rect.height() > 0) {
        Texture *t = new Texture(this, rect, image);
        m_pending_uploads << t;
        return t;
    }
    return nullptr;
}
}  // namespace QSGRhiAtlasTexture

//  from ../qtdeclarative/src/quick/scenegraph/util/qsgrhiatlastexture.cpp, line 131, as _ZN18QSGRhiAtlasTexture9AtlasBase10invalidateEv
namespace QSGRhiAtlasTexture {
inline void AtlasBase::invalidate()
{
    delete m_texture;
    m_texture = nullptr;
}
}  // namespace QSGRhiAtlasTexture

//  from ../qtdeclarative/src/quick/scenegraph/util/qsgrhiatlastexture.cpp, line 57, as _ZN18QSGRhiAtlasTexture7ManagerD1Ev
namespace QSGRhiAtlasTexture {
inline Manager::~Manager()
{
    Q_ASSERT(m_atlas == nullptr);
    Q_ASSERT(m_atlases.isEmpty());
}
}  // namespace QSGRhiAtlasTexture

//  from ../qtdeclarative/src/quick/scenegraph/util/qsgrhiatlastexture.cpp, line 63, as _ZN18QSGRhiAtlasTexture7Manager10invalidateEv
namespace QSGRhiAtlasTexture {
inline void Manager::invalidate()
{
    if (m_atlas) {
        m_atlas->invalidate();
        m_atlas->deleteLater();
        m_atlas = nullptr;
    }

    QHash<unsigned int, QSGCompressedAtlasTexture::Atlas*>::iterator i = m_atlases.begin();
    while (i != m_atlases.end()) {
        i.value()->invalidate();
        i.value()->deleteLater();
        ++i;
    }
    m_atlases.clear();
}
}  // namespace QSGRhiAtlasTexture
//  -----------------------------------------------------------------------

//  A QSGRhiAtlasTexture::Manager that Python can take functions over in. Every QSGRhiAtlasTexture::Manager
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSGRhiAtlasTexture_ManagerCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSGRhiAtlasTexture_ManagerCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSGRhiAtlasTexture_ManagerCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSGRhiAtlasTexture_ManagerCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSGRhiAtlasTexture_ManagerCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSGRhiAtlasTexture_ManagerCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSGRhiAtlasTexture_ManagerCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSGRhiAtlasTexture_Manager : public QSGRhiAtlasTexture::Manager {
public:
  using QSGRhiAtlasTexture::Manager::Manager;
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
      CuteQSGRhiAtlasTexture_ManagerCall0 call = reinterpret_cast<CuteQSGRhiAtlasTexture_ManagerCall0>(taken[0]);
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
      CuteQSGRhiAtlasTexture_ManagerCall1 call = reinterpret_cast<CuteQSGRhiAtlasTexture_ManagerCall1>(taken[1]);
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
      CuteQSGRhiAtlasTexture_ManagerCall2 call = reinterpret_cast<CuteQSGRhiAtlasTexture_ManagerCall2>(taken[2]);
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
      CuteQSGRhiAtlasTexture_ManagerCall3 call = reinterpret_cast<CuteQSGRhiAtlasTexture_ManagerCall3>(taken[3]);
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
      CuteQSGRhiAtlasTexture_ManagerCall4 call = reinterpret_cast<CuteQSGRhiAtlasTexture_ManagerCall4>(taken[4]);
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
      CuteQSGRhiAtlasTexture_ManagerCall5 call = reinterpret_cast<CuteQSGRhiAtlasTexture_ManagerCall5>(taken[5]);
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
      CuteQSGRhiAtlasTexture_ManagerCall6 call = reinterpret_cast<CuteQSGRhiAtlasTexture_ManagerCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QSGRhiAtlasTexture::Manager::metaObject();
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
    return QSGRhiAtlasTexture::Manager::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSGRhiAtlasTexture::Manager::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QSGRhiAtlasTexture7Manager10metaObjectEv(
    const QSGRhiAtlasTexture::Manager *self) {
  return self->metaObject();
}

//  void *QSGRhiAtlasTexture::Manager::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QSGRhiAtlasTexture7Manager11qt_metacastEPKc(
    QSGRhiAtlasTexture::Manager *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSGRhiAtlasTexture::Manager::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QSGRhiAtlasTexture7Manager11qt_metacallEN11QMetaObject4CallEiPPv(
    QSGRhiAtlasTexture::Manager *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSGRhiAtlasTexture::Manager::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QSGRhiAtlasTexture7Manager2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSGRhiAtlasTexture::Manager::tr(s, c, n));
}

//  QSGRhiAtlasTexture::Manager::~Manager()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSGRhiAtlasTexture7ManagerD1Ev(
    QSGRhiAtlasTexture::Manager *self) {
  delete self;
}

//  void QSGRhiAtlasTexture::Manager::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSGRhiAtlasTexture7Manager10invalidateEv(
    QSGRhiAtlasTexture::Manager *self) {
  self->invalidate();
}

//  a Python function taken by a CuteQSGRhiAtlasTexture_Manager, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGRhiAtlasTexture_Manager(
    QSGRhiAtlasTexture::Manager *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGRhiAtlasTexture_Manager *>(self)->take(key, call);
}

//  the method list moc wrote for QSGRhiAtlasTexture::Manager, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSGRhiAtlasTexture_Manager() {
  return &QSGRhiAtlasTexture::Manager::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>

//  reads the data member QSGDefaultRenderContext *
//      QSGRhiAtlasTexture::Manager::m_rc
extern "C" Q_DECL_EXPORT
QSGDefaultRenderContext *ritual_get_18QSGRhiAtlasTexture7Manager4m_rc(
    QSGRhiAtlasTexture::Manager *self) {
  return self->m_rc;
}

//  writes the data member QSGDefaultRenderContext *
//      QSGRhiAtlasTexture::Manager::m_rc
extern "C" Q_DECL_EXPORT
void ritual_set_18QSGRhiAtlasTexture7Manager4m_rc(
    QSGRhiAtlasTexture::Manager *self,
    QSGDefaultRenderContext *value) {
  self->m_rc = value;
}

//  reads the data member QRhi * QSGRhiAtlasTexture::Manager::m_rhi
extern "C" Q_DECL_EXPORT
QRhi *ritual_get_18QSGRhiAtlasTexture7Manager5m_rhi(
    QSGRhiAtlasTexture::Manager *self) {
  return self->m_rhi;
}

//  writes the data member QRhi * QSGRhiAtlasTexture::Manager::m_rhi
extern "C" Q_DECL_EXPORT
void ritual_set_18QSGRhiAtlasTexture7Manager5m_rhi(
    QSGRhiAtlasTexture::Manager *self,
    QRhi *value) {
  self->m_rhi = value;
}

//  reads the data member Atlas * QSGRhiAtlasTexture::Manager::m_atlas
extern "C" Q_DECL_EXPORT
QSGRhiAtlasTexture::Atlas *ritual_get_18QSGRhiAtlasTexture7Manager7m_atlas(
    QSGRhiAtlasTexture::Manager *self) {
  return self->m_atlas;
}

//  writes the data member Atlas * QSGRhiAtlasTexture::Manager::m_atlas
extern "C" Q_DECL_EXPORT
void ritual_set_18QSGRhiAtlasTexture7Manager7m_atlas(
    QSGRhiAtlasTexture::Manager *self,
    QSGRhiAtlasTexture::Atlas *value) {
  self->m_atlas = value;
}

//  reads the data member QSize QSGRhiAtlasTexture::Manager::m_atlas_size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_18QSGRhiAtlasTexture7Manager12m_atlas_size(
    QSGRhiAtlasTexture::Manager *self) {
  return &self->m_atlas_size;
}

//  writes the data member QSize QSGRhiAtlasTexture::Manager::m_atlas_size
extern "C" Q_DECL_EXPORT
void ritual_set_18QSGRhiAtlasTexture7Manager12m_atlas_size(
    QSGRhiAtlasTexture::Manager *self,
    const QSize *value) {
  self->m_atlas_size = *value;
}

//  reads the data member int QSGRhiAtlasTexture::Manager::m_atlas_size_limit
extern "C" Q_DECL_EXPORT
int ritual_get_18QSGRhiAtlasTexture7Manager18m_atlas_size_limit(
    QSGRhiAtlasTexture::Manager *self) {
  return self->m_atlas_size_limit;
}

//  writes the data member int
//      QSGRhiAtlasTexture::Manager::m_atlas_size_limit
extern "C" Q_DECL_EXPORT
void ritual_set_18QSGRhiAtlasTexture7Manager18m_atlas_size_limit(
    QSGRhiAtlasTexture::Manager *self,
    int value) {
  self->m_atlas_size_limit = value;
}
