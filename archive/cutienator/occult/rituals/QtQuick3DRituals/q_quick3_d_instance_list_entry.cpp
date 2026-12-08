//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dinstancing_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dinstancing_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qquaternion.h>
#include <QtGui/qcolor.h>
#include <QtQuick3D/qquick3dobject.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QQuick3DInstanceListEntry may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuick3DInstanceListEntry : QQuick3DInstanceListEntry {
  using QQuick3DInstanceListEntry::updateSpatialNode;
};

//  A QQuick3DInstanceListEntry that Python can take functions over in. Every QQuick3DInstanceListEntry
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQQuick3DInstanceListEntryCall0)(const void *, QSSGRenderGraphObject *, int *);
typedef void (*CuteQQuick3DInstanceListEntryCall1)(const void *, int *);
typedef void (*CuteQQuick3DInstanceListEntryCall2)(const void *, int, const QQuick3DObject::ItemChangeData *, int *);
typedef void (*CuteQQuick3DInstanceListEntryCall3)(const void *, int *);
typedef void (*CuteQQuick3DInstanceListEntryCall4)(const void *, int *);
typedef void (*CuteQQuick3DInstanceListEntryCall5)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DInstanceListEntryCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DInstanceListEntryCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DInstanceListEntryCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DInstanceListEntryCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DInstanceListEntryCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DInstanceListEntryCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DInstanceListEntryCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuick3DInstanceListEntry : public QQuick3DInstanceListEntry {
public:
  using QQuick3DInstanceListEntry::QQuick3DInstanceListEntry;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN14QQuick3DObject17updateSpatialNodeEP21QSSGRenderGraphObject")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject12markAllDirtyEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject7preSyncEv")) {
      taken[5] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QSSGRenderGraphObject
  //      *QQuick3DInstanceListEntry::updateSpatialNode(QSSGRenderGraphObje
  //      ct *a0)
  QSSGRenderGraphObject *updateSpatialNode(
      QSSGRenderGraphObject *a0) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuick3DInstanceListEntryCall0 call = reinterpret_cast<CuteQQuick3DInstanceListEntryCall0>(taken[0]);
      void * given = call(this, a0, &handled);
      if (handled) return static_cast<QSSGRenderGraphObject *>(given);
    }
    return QQuick3DInstanceListEntry::updateSpatialNode(a0);
  }

  //  void QQuick3DObject::markAllDirty()
  void markAllDirty() override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuick3DInstanceListEntryCall1 call = reinterpret_cast<CuteQQuick3DInstanceListEntryCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::markAllDirty();
  }

  //  void QQuick3DObject::itemChange(ItemChange a0, const ItemChangeData
  //      &a1)
  void itemChange(
      QQuick3DObject::ItemChange a0,
      const QQuick3DObject::ItemChangeData &a1) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuick3DInstanceListEntryCall2 call = reinterpret_cast<CuteQQuick3DInstanceListEntryCall2>(taken[2]);
      call(this, static_cast<int>(a0), &a1, &handled);
      if (handled) return;
    }
    QQuick3DObject::itemChange(a0, a1);
  }

  //  void QQuick3DObject::classBegin()
  void classBegin() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuick3DInstanceListEntryCall3 call = reinterpret_cast<CuteQQuick3DInstanceListEntryCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::classBegin();
  }

  //  void QQuick3DObject::componentComplete()
  void componentComplete() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuick3DInstanceListEntryCall4 call = reinterpret_cast<CuteQQuick3DInstanceListEntryCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::componentComplete();
  }

  //  void QQuick3DObject::preSync()
  void preSync() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuick3DInstanceListEntryCall5 call = reinterpret_cast<CuteQQuick3DInstanceListEntryCall5>(taken[5]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::preSync();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuick3DInstanceListEntryCall6 call = reinterpret_cast<CuteQQuick3DInstanceListEntryCall6>(taken[6]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuick3DInstanceListEntryCall7 call = reinterpret_cast<CuteQQuick3DInstanceListEntryCall7>(taken[7]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuick3DInstanceListEntryCall8 call = reinterpret_cast<CuteQQuick3DInstanceListEntryCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuick3DInstanceListEntryCall9 call = reinterpret_cast<CuteQQuick3DInstanceListEntryCall9>(taken[9]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuick3DInstanceListEntryCall10 call = reinterpret_cast<CuteQQuick3DInstanceListEntryCall10>(taken[10]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuick3DInstanceListEntryCall11 call = reinterpret_cast<CuteQQuick3DInstanceListEntryCall11>(taken[11]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuick3DInstanceListEntryCall12 call = reinterpret_cast<CuteQQuick3DInstanceListEntryCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : QQuick3DInstanceListEntry::metaObject();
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
    return QQuick3DInstanceListEntry::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuick3DInstanceListEntry::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK25QQuick3DInstanceListEntry10metaObjectEv(
    const QQuick3DInstanceListEntry *self) {
  return self->metaObject();
}

//  void *QQuick3DInstanceListEntry::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN25QQuick3DInstanceListEntry11qt_metacastEPKc(
    QQuick3DInstanceListEntry *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DInstanceListEntry::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN25QQuick3DInstanceListEntry11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DInstanceListEntry *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DInstanceListEntry::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN25QQuick3DInstanceListEntry2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DInstanceListEntry::tr(s, c, n));
}

//  QQuick3DInstanceListEntry::QQuick3DInstanceListEntry(QQuick3DObject
//      *parent)
extern "C" Q_DECL_EXPORT
QQuick3DInstanceListEntry *ritual_ZN25QQuick3DInstanceListEntryC1EP14QQuick3DObject(
    QQuick3DObject *parent) {
  return new CuteQQuick3DInstanceListEntry(parent);
}

//  QQuick3DInstanceListEntry::~QQuick3DInstanceListEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuick3DInstanceListEntryD1Ev(
    QQuick3DInstanceListEntry *self) {
  delete self;
}

//  QVector3D QQuick3DInstanceListEntry::position() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK25QQuick3DInstanceListEntry8positionEv(
    const QQuick3DInstanceListEntry *self) {
  return new QVector3D(self->position());
}

//  QVector3D QQuick3DInstanceListEntry::scale() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK25QQuick3DInstanceListEntry5scaleEv(
    const QQuick3DInstanceListEntry *self) {
  return new QVector3D(self->scale());
}

//  QVector3D QQuick3DInstanceListEntry::eulerRotation() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK25QQuick3DInstanceListEntry13eulerRotationEv(
    const QQuick3DInstanceListEntry *self) {
  return new QVector3D(self->eulerRotation());
}

//  QQuaternion QQuick3DInstanceListEntry::rotation() const
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_ZNK25QQuick3DInstanceListEntry8rotationEv(
    const QQuick3DInstanceListEntry *self) {
  return new QQuaternion(self->rotation());
}

//  QColor QQuick3DInstanceListEntry::color() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK25QQuick3DInstanceListEntry5colorEv(
    const QQuick3DInstanceListEntry *self) {
  return new QColor(self->color());
}

//  QVector4D QQuick3DInstanceListEntry::customData() const
extern "C" Q_DECL_EXPORT
QVector4D *ritual_ZNK25QQuick3DInstanceListEntry10customDataEv(
    const QQuick3DInstanceListEntry *self) {
  return new QVector4D(self->customData());
}

//  void QQuick3DInstanceListEntry::setPosition(QVector3D position)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuick3DInstanceListEntry11setPositionE9QVector3D(
    QQuick3DInstanceListEntry *self,
    const QVector3D *position) {
  self->setPosition(*position);
}

//  void QQuick3DInstanceListEntry::setScale(QVector3D scale)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuick3DInstanceListEntry8setScaleE9QVector3D(
    QQuick3DInstanceListEntry *self,
    const QVector3D *scale) {
  self->setScale(*scale);
}

//  void QQuick3DInstanceListEntry::setEulerRotation(QVector3D eulerRotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuick3DInstanceListEntry16setEulerRotationE9QVector3D(
    QQuick3DInstanceListEntry *self,
    const QVector3D *eulerRotation) {
  self->setEulerRotation(*eulerRotation);
}

//  void QQuick3DInstanceListEntry::setRotation(QQuaternion rotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuick3DInstanceListEntry11setRotationE11QQuaternion(
    QQuick3DInstanceListEntry *self,
    const QQuaternion *rotation) {
  self->setRotation(*rotation);
}

//  void QQuick3DInstanceListEntry::setColor(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuick3DInstanceListEntry8setColorE6QColor(
    QQuick3DInstanceListEntry *self,
    const QColor *color) {
  self->setColor(*color);
}

//  void QQuick3DInstanceListEntry::setCustomData(QVector4D customData)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuick3DInstanceListEntry13setCustomDataE9QVector4D(
    QQuick3DInstanceListEntry *self,
    const QVector4D *customData) {
  self->setCustomData(*customData);
}

//  void QQuick3DInstanceListEntry::positionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuick3DInstanceListEntry15positionChangedEv(
    QQuick3DInstanceListEntry *self) {
  self->positionChanged();
}

//  void QQuick3DInstanceListEntry::scaleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuick3DInstanceListEntry12scaleChangedEv(
    QQuick3DInstanceListEntry *self) {
  self->scaleChanged();
}

//  void QQuick3DInstanceListEntry::eulerRotationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuick3DInstanceListEntry20eulerRotationChangedEv(
    QQuick3DInstanceListEntry *self) {
  self->eulerRotationChanged();
}

//  void QQuick3DInstanceListEntry::rotationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuick3DInstanceListEntry15rotationChangedEv(
    QQuick3DInstanceListEntry *self) {
  self->rotationChanged();
}

//  void QQuick3DInstanceListEntry::colorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuick3DInstanceListEntry12colorChangedEv(
    QQuick3DInstanceListEntry *self) {
  self->colorChanged();
}

//  void QQuick3DInstanceListEntry::customDataChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuick3DInstanceListEntry17customDataChangedEv(
    QQuick3DInstanceListEntry *self) {
  self->customDataChanged();
}

//  void QQuick3DInstanceListEntry::changed()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuick3DInstanceListEntry7changedEv(
    QQuick3DInstanceListEntry *self) {
  self->changed();
}

//  QSSGRenderGraphObject
//      *QQuick3DInstanceListEntry::updateSpatialNode(QSSGRenderGraphObject
//      *a0)
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_ZN25QQuick3DInstanceListEntry17updateSpatialNodeEP21QSSGRenderGraphObject(
    QQuick3DInstanceListEntry *self,
    QSSGRenderGraphObject *a0) {
  return self->updateSpatialNode(a0);
}

//  a Python function taken by a CuteQQuick3DInstanceListEntry, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DInstanceListEntry(
    QQuick3DInstanceListEntry *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DInstanceListEntry *>(self)->take(key, call);
}

//  the method list moc wrote for QQuick3DInstanceListEntry, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuick3DInstanceListEntry() {
  return &QQuick3DInstanceListEntry::staticMetaObject;
}

//  QSSGRenderGraphObject
//      *QQuick3DInstanceListEntry::updateSpatialNode(QSSGRenderGraphObject
//      *a0)
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_own_ZN25QQuick3DInstanceListEntry17updateSpatialNodeEP21QSSGRenderGraphObject(
    QQuick3DInstanceListEntry *self,
    QSSGRenderGraphObject *a0) {
  return static_cast<OwnQQuick3DInstanceListEntry *>(self)->OwnQQuick3DInstanceListEntry::updateSpatialNode(
      a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QVector3D QQuick3DInstanceListEntry::m_position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_25QQuick3DInstanceListEntry10m_position(
    QQuick3DInstanceListEntry *self) {
  return &self->m_position;
}

//  writes the data member QVector3D QQuick3DInstanceListEntry::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuick3DInstanceListEntry10m_position(
    QQuick3DInstanceListEntry *self,
    const QVector3D *value) {
  self->m_position = *value;
}

//  reads the data member QVector3D QQuick3DInstanceListEntry::m_scale
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_25QQuick3DInstanceListEntry7m_scale(
    QQuick3DInstanceListEntry *self) {
  return &self->m_scale;
}

//  writes the data member QVector3D QQuick3DInstanceListEntry::m_scale
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuick3DInstanceListEntry7m_scale(
    QQuick3DInstanceListEntry *self,
    const QVector3D *value) {
  self->m_scale = *value;
}

//  reads the data member QVector3D
//      QQuick3DInstanceListEntry::m_eulerRotation
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_25QQuick3DInstanceListEntry15m_eulerRotation(
    QQuick3DInstanceListEntry *self) {
  return &self->m_eulerRotation;
}

//  writes the data member QVector3D
//      QQuick3DInstanceListEntry::m_eulerRotation
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuick3DInstanceListEntry15m_eulerRotation(
    QQuick3DInstanceListEntry *self,
    const QVector3D *value) {
  self->m_eulerRotation = *value;
}

//  reads the data member QQuaternion QQuick3DInstanceListEntry::m_rotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_25QQuick3DInstanceListEntry10m_rotation(
    QQuick3DInstanceListEntry *self) {
  return &self->m_rotation;
}

//  writes the data member QQuaternion QQuick3DInstanceListEntry::m_rotation
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuick3DInstanceListEntry10m_rotation(
    QQuick3DInstanceListEntry *self,
    const QQuaternion *value) {
  self->m_rotation = *value;
}

//  reads the data member QColor QQuick3DInstanceListEntry::m_color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_25QQuick3DInstanceListEntry7m_color(
    QQuick3DInstanceListEntry *self) {
  return &self->m_color;
}

//  writes the data member QColor QQuick3DInstanceListEntry::m_color
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuick3DInstanceListEntry7m_color(
    QQuick3DInstanceListEntry *self,
    const QColor *value) {
  self->m_color = *value;
}

//  reads the data member QVector4D QQuick3DInstanceListEntry::m_customData
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_25QQuick3DInstanceListEntry12m_customData(
    QQuick3DInstanceListEntry *self) {
  return &self->m_customData;
}

//  writes the data member QVector4D QQuick3DInstanceListEntry::m_customData
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuick3DInstanceListEntry12m_customData(
    QQuick3DInstanceListEntry *self,
    const QVector4D *value) {
  self->m_customData = *value;
}

//  reads the data member bool QQuick3DInstanceListEntry::m_useEulerRotation
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuick3DInstanceListEntry18m_useEulerRotation(
    QQuick3DInstanceListEntry *self) {
  return self->m_useEulerRotation;
}

//  writes the data member bool QQuick3DInstanceListEntry::m_useEulerRotation
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuick3DInstanceListEntry18m_useEulerRotation(
    QQuick3DInstanceListEntry *self,
    bool value) {
  self->m_useEulerRotation = value;
}

//  QList<QQuick3DInstanceListEntry *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuick3DInstanceListEntry *> *ritual_list_make_QQuick3DInstanceListEntry_ptr() {
  return new QList<QQuick3DInstanceListEntry *>();
}

//  void QList<QQuick3DInstanceListEntry *>::append(const
//      QQuick3DInstanceListEntry * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuick3DInstanceListEntry_ptr(
    QList<QQuick3DInstanceListEntry *> *self,
    QQuick3DInstanceListEntry *element) {
  self->append(element);
}

//  qsizetype QList<QQuick3DInstanceListEntry *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuick3DInstanceListEntry_ptr(
    const QList<QQuick3DInstanceListEntry *> *self) {
  return self->size();
}

//  const QQuick3DInstanceListEntry * &QList<QQuick3DInstanceListEntry
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuick3DInstanceListEntry *ritual_list_at_QQuick3DInstanceListEntry_ptr(
    const QList<QQuick3DInstanceListEntry *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQuick3DInstanceListEntry *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuick3DInstanceListEntry_ptr(
    QList<QQuick3DInstanceListEntry *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QQuick3DInstanceListEntry *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuick3DInstanceListEntry_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQuick3DInstanceListEntry *>>());
}

//  the QMetaSequence of QList<QQuick3DInstanceListEntry *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuick3DInstanceListEntry_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuick3DInstanceListEntry *>>());
}
