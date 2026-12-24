//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/qentity.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by
//  hand, instances of templates of the class: 3; and on 2026-12-24:
//  'cuteForgetAsItGoes' behind 'addComponent' (the ledger's P260). Kept as
//  it is when the generator runs again. Edited by hand on 2026-12-24 (the
//  ledger's P275): 'cuteHearComponent', 'addComponent', 'removeComponent'.
//  Edited by hand on 2026-12-24 (the ledger's P288): 'CuteQt3DCore_QEntity',
//  'CutePlacedQt3DCore_QEntity', 'ritual_cute_placed_size_Qt3DCore_QEntity',
//  'ritual_cute_place_Qt3DCore_QEntity'.
#include <new>
#include <Qt3DCore/qentity.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <Qt3DCore/Qt3DCore>
#include <Qt3DCore/qcomponent.h>
#include <Qt3DCore/qtransform.h>
#include <QtCore/qlist.h>

//  Of cute_scene_parts.cpp.
void cuteForgetAsItGoes(
    Qt3DCore::QEntity *entity, Qt3DCore::QComponent *component);

//  Of cute_components_leave.cpp.
void cuteHearComponent(
    Qt3DCore::QEntity *entity, Qt3DCore::QComponent *component);

//  A Qt3DCore::QEntity that Python can take functions over in. Every Qt3DCore::QEntity
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DCore_QEntityCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DCore_QEntityCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QEntityCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QEntityCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QEntityCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QEntityCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QEntityCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DCore_QEntity : public Qt3DCore::QEntity {
public:
  using Qt3DCore::QEntity::QEntity;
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
      CuteQt3DCore_QEntityCall0 call = reinterpret_cast<CuteQt3DCore_QEntityCall0>(taken[0]);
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
      CuteQt3DCore_QEntityCall1 call = reinterpret_cast<CuteQt3DCore_QEntityCall1>(taken[1]);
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
      CuteQt3DCore_QEntityCall2 call = reinterpret_cast<CuteQt3DCore_QEntityCall2>(taken[2]);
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
      CuteQt3DCore_QEntityCall3 call = reinterpret_cast<CuteQt3DCore_QEntityCall3>(taken[3]);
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
      CuteQt3DCore_QEntityCall4 call = reinterpret_cast<CuteQt3DCore_QEntityCall4>(taken[4]);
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
      CuteQt3DCore_QEntityCall5 call = reinterpret_cast<CuteQt3DCore_QEntityCall5>(taken[5]);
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
      CuteQt3DCore_QEntityCall6 call = reinterpret_cast<CuteQt3DCore_QEntityCall6>(taken[6]);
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

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return Qt3DCore::QEntity::metaObject();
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
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
                            cuteArguments))
      return -1;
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
    return Qt3DCore::QEntity::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DCore::QEntity::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK8Qt3DCore7QEntity10metaObjectEv(
    const Qt3DCore::QEntity *self) {
  return self->metaObject();
}

//  void *Qt3DCore::QEntity::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8Qt3DCore7QEntity11qt_metacastEPKc(
    Qt3DCore::QEntity *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DCore::QEntity::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN8Qt3DCore7QEntity11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DCore::QEntity *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DCore::QEntity::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN8Qt3DCore7QEntity2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DCore::QEntity::tr(s, c, n));
}

//  Qt3DCore::QEntity::QEntity(QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DCore::QEntity *ritual_ZN8Qt3DCore7QEntityC1EPNS_5QNodeE(
    Qt3DCore::QNode *parent) {
  return new CuteQt3DCore_QEntity(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQt3DCore_QEntity final : public CuteQt3DCore_QEntity {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQt3DCore_QEntity(CuteEnd end)
      : CuteQt3DCore_QEntity(static_cast<Qt3DCore::QNode *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQt3DCore_QEntity() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_Qt3DCore_QEntity(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQt3DCore_QEntity));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
Qt3DCore::QEntity *ritual_cute_place_Qt3DCore_QEntity(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQt3DCore_QEntity(
      reinterpret_cast<CutePlacedQt3DCore_QEntity::CuteEnd>(end));
}

//  Qt3DCore::QEntity::~QEntity()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore7QEntityD1Ev(Qt3DCore::QEntity *self) {
  delete self;
}

//  QComponentVector Qt3DCore::QEntity::components() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QComponentVector *ritual_ZNK8Qt3DCore7QEntity10componentsEv(
    const Qt3DCore::QEntity *self) {
  return new Qt3DCore::QComponentVector(self->components());
}

//  void Qt3DCore::QEntity::addComponent(QComponent *comp)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore7QEntity12addComponentEPNS_10QComponentE(
    Qt3DCore::QEntity *self,
    Qt3DCore::QComponent *comp) {
  self->addComponent(comp);
  cuteForgetAsItGoes(self, comp);
  cuteHearComponent(self, comp);
}

//  void Qt3DCore::QEntity::removeComponent(QComponent *comp)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore7QEntity15removeComponentEPNS_10QComponentE(
    Qt3DCore::QEntity *self,
    Qt3DCore::QComponent *comp) {
  self->removeComponent(comp);
  cuteHearComponent(self, comp);
}

//  QEntity *Qt3DCore::QEntity::parentEntity() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QEntity *ritual_ZNK8Qt3DCore7QEntity12parentEntityEv(
    const Qt3DCore::QEntity *self) {
  return self->parentEntity();
}





//  a Python function taken by a CuteQt3DCore_QEntity, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QEntity(
    Qt3DCore::QEntity *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QEntity *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DCore::QEntity, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DCore_QEntity() {
  return &Qt3DCore::QEntity::staticMetaObject;
}

//  a Qt3DCore::QComponentVector a ritual of Qt3DCore::QEntity gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DCore_QEntity__Qt3DCore_QComponentVector(
    Qt3DCore::QComponentVector *self) {
  delete self;
}

//  QList<QObject *> Qt3DCore::QEntity::componentsOfType<QObject>() const
extern "C" Q_DECL_EXPORT
QList<QObject *> * ritual_ZNK8Qt3DCore7QEntity16componentsOfTypeI7QObjectEE5QListIPT_Ev(
    const Qt3DCore::QEntity *self) {
  return new QList<QObject *>(self->componentsOfType<QObject>());
}

//  QList<Qt3DCore::QComponent *>
//      Qt3DCore::QEntity::componentsOfType<Qt3DCore::QComponent>() const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QComponent *> * ritual_ZNK8Qt3DCore7QEntity16componentsOfTypeINS_10QComponentEEE5QListIPT_Ev(
    const Qt3DCore::QEntity *self) {
  return new QList<Qt3DCore::QComponent *>(self->componentsOfType<Qt3DCore::QComponent>());
}

//  QList<Qt3DCore::QTransform *>
//      Qt3DCore::QEntity::componentsOfType<Qt3DCore::QTransform>() const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QTransform *> * ritual_ZNK8Qt3DCore7QEntity16componentsOfTypeINS_10QTransformEEE5QListIPT_Ev(
    const Qt3DCore::QEntity *self) {
  return new QList<Qt3DCore::QTransform *>(self->componentsOfType<Qt3DCore::QTransform>());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QList<Qt3DCore::QEntity *>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QEntity *> *ritual_list_make_Qt3DCore__QEntity_ptr() {
  return new QList<Qt3DCore::QEntity *>();
}

//  void QList<Qt3DCore::QEntity *>::append(const Qt3DCore::QEntity * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DCore__QEntity_ptr(
    QList<Qt3DCore::QEntity *> *self,
    Qt3DCore::QEntity *element) {
  self->append(element);
}

//  qsizetype QList<Qt3DCore::QEntity *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DCore__QEntity_ptr(
    const QList<Qt3DCore::QEntity *> *self) {
  return self->size();
}

//  const Qt3DCore::QEntity * &QList<Qt3DCore::QEntity *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
Qt3DCore::QEntity *ritual_list_at_Qt3DCore__QEntity_ptr(
    const QList<Qt3DCore::QEntity *> *self,
    long long index) {
  return self->at(index);
}

//  QList<Qt3DCore::QEntity *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DCore__QEntity_ptr(
    QList<Qt3DCore::QEntity *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<Qt3DCore::QEntity *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DCore__QEntity_ptr() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DCore::QEntity *>>());
}

//  the QMetaSequence of QList<Qt3DCore::QEntity *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DCore__QEntity_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DCore::QEntity *>>());
}
