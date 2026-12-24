//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qactiongroup.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQActionGroup', 'CutePlacedQActionGroup',
//  'ritual_cute_placed_size_QActionGroup', 'ritual_cute_place_QActionGroup',
//  written by hand on 2026-12-24, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(action)
#if QT_CONFIG(action)
#include <QtGui/qactiongroup.h>
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#if QT_CONFIG(action)
#include <QtGui/qaction.h>
#endif
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QActionGroup that Python can take functions over in. Every QActionGroup
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQActionGroupCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQActionGroupCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQActionGroupCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQActionGroupCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQActionGroupCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQActionGroupCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQActionGroupCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQActionGroup : public QActionGroup {
public:
  using QActionGroup::QActionGroup;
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
      CuteQActionGroupCall0 call = reinterpret_cast<CuteQActionGroupCall0>(taken[0]);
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
      CuteQActionGroupCall1 call = reinterpret_cast<CuteQActionGroupCall1>(taken[1]);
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
      CuteQActionGroupCall2 call = reinterpret_cast<CuteQActionGroupCall2>(taken[2]);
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
      CuteQActionGroupCall3 call = reinterpret_cast<CuteQActionGroupCall3>(taken[3]);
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
      CuteQActionGroupCall4 call = reinterpret_cast<CuteQActionGroupCall4>(taken[4]);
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
      CuteQActionGroupCall5 call = reinterpret_cast<CuteQActionGroupCall5>(taken[5]);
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
      CuteQActionGroupCall6 call = reinterpret_cast<CuteQActionGroupCall6>(taken[6]);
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
    return QActionGroup::metaObject();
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
    return QActionGroup::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QActionGroup::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QActionGroup10metaObjectEv(
    const QActionGroup *self) {
  return self->metaObject();
}

//  void *QActionGroup::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QActionGroup11qt_metacastEPKc(
    QActionGroup *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QActionGroup::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QActionGroup11qt_metacallEN11QMetaObject4CallEiPPv(
    QActionGroup *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QActionGroup::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QActionGroup2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QActionGroup::tr(s, c, n));
}



//  QActionGroup::QActionGroup(QObject *parent)
extern "C" Q_DECL_EXPORT
QActionGroup *ritual_ZN12QActionGroupC1EP7QObject(QObject *parent) {
  return new CuteQActionGroup(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQActionGroup final : public CuteQActionGroup {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQActionGroup(CuteEnd end)
      : CuteQActionGroup(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQActionGroup() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QActionGroup(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQActionGroup));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QActionGroup *ritual_cute_place_QActionGroup(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQActionGroup(
      reinterpret_cast<CutePlacedQActionGroup::CuteEnd>(end));
}

//  QActionGroup::~QActionGroup()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QActionGroupD1Ev(QActionGroup *self) {
  delete self;
}

//  QAction *QActionGroup::addAction(QAction *a)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN12QActionGroup9addActionEP7QAction(
    QActionGroup *self,
    QAction *a) {
  return self->addAction(a);
}

//  QAction *QActionGroup::addAction(const QString &text)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN12QActionGroup9addActionERK7QString(
    QActionGroup *self,
    const QString *text) {
  return self->addAction(*text);
}

//  QAction *QActionGroup::addAction(const QIcon &icon, const QString &text)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN12QActionGroup9addActionERK5QIconRK7QString(
    QActionGroup *self,
    const QIcon *icon,
    const QString *text) {
  return self->addAction(*icon, *text);
}

//  void QActionGroup::removeAction(QAction *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QActionGroup12removeActionEP7QAction(
    QActionGroup *self,
    QAction *a) {
  self->removeAction(a);
}

//  QList<QAction *> QActionGroup::actions() const
extern "C" Q_DECL_EXPORT
QList<QAction *> *ritual_ZNK12QActionGroup7actionsEv(
    const QActionGroup *self) {
  return new QList<QAction *>(self->actions());
}

//  QAction *QActionGroup::checkedAction() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK12QActionGroup13checkedActionEv(
    const QActionGroup *self) {
  return self->checkedAction();
}

//  bool QActionGroup::isExclusive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QActionGroup11isExclusiveEv(const QActionGroup *self) {
  return self->isExclusive();
}

//  bool QActionGroup::isEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QActionGroup9isEnabledEv(const QActionGroup *self) {
  return self->isEnabled();
}

//  bool QActionGroup::isVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QActionGroup9isVisibleEv(const QActionGroup *self) {
  return self->isVisible();
}

//  ExclusionPolicy QActionGroup::exclusionPolicy() const
extern "C" Q_DECL_EXPORT
QActionGroup::ExclusionPolicy ritual_ZNK12QActionGroup15exclusionPolicyEv(
    const QActionGroup *self) {
  return self->exclusionPolicy();
}

//  void QActionGroup::setEnabled(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QActionGroup10setEnabledEb(QActionGroup *self, bool a0) {
  self->setEnabled(a0);
}

//  void QActionGroup::setDisabled(bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QActionGroup11setDisabledEb(QActionGroup *self, bool b) {
  self->setDisabled(b);
}

//  void QActionGroup::setVisible(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QActionGroup10setVisibleEb(QActionGroup *self, bool a0) {
  self->setVisible(a0);
}

//  void QActionGroup::setExclusive(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QActionGroup12setExclusiveEb(QActionGroup *self, bool a0) {
  self->setExclusive(a0);
}

//  void QActionGroup::setExclusionPolicy(ExclusionPolicy policy)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QActionGroup18setExclusionPolicyENS_15ExclusionPolicyE(
    QActionGroup *self,
    QActionGroup::ExclusionPolicy policy) {
  self->setExclusionPolicy(policy);
}

//  void QActionGroup::triggered(QAction *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QActionGroup9triggeredEP7QAction(
    QActionGroup *self,
    QAction *a0) {
  self->triggered(a0);
}

//  void QActionGroup::hovered(QAction *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QActionGroup7hoveredEP7QAction(
    QActionGroup *self,
    QAction *a0) {
  self->hovered(a0);
}





//  a Python function taken by a CuteQActionGroup, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QActionGroup(
    QActionGroup *self,
    const char *key,
    void *call) {
  return static_cast<CuteQActionGroup *>(self)->take(key, call);
}

//  the method list moc wrote for QActionGroup, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QActionGroup() {
  return &QActionGroup::staticMetaObject;
}

#endif  // QT_CONFIG(action)
#endif  // QT_CONFIG(action)

//  Added by hand on 2026-11-30: the rituals of QHash<QString, QActionGroup
//  *>, which the cute class calls; written as the generator writes those of
//  other maps.
#if QT_CONFIG(action)
#if QT_CONFIG(action)
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QString, QActionGroup *>: QHash<QString, QActionGroup *>()
extern "C" Q_DECL_EXPORT
QHash<QString, QActionGroup *> *ritual_map_make_QHash_QString_QActionGroup_ptr() {
  return new QHash<QString, QActionGroup *>();
}

//  QHash<QString, QActionGroup *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QString_QActionGroup_ptr(
    QHash<QString, QActionGroup *> *self,
    const QString *key,
    QActionGroup *value) {
  self->insert(*key, value);
}

//  QHash<QString, QActionGroup *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QString_QActionGroup_ptr(
    const QHash<QString, QActionGroup *> *self) {
  return self->size();
}

//  QHash<QString, QActionGroup *>: the key at a place
extern "C" Q_DECL_EXPORT
QString * ritual_map_key_QHash_QString_QActionGroup_ptr(
    const QHash<QString, QActionGroup *> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QHash<QString, QActionGroup *>: the value at a place
extern "C" Q_DECL_EXPORT
QActionGroup *ritual_map_value_QHash_QString_QActionGroup_ptr(
    const QHash<QString, QActionGroup *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QString, QActionGroup *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QString_QActionGroup_ptr(
    const QHash<QString, QActionGroup *> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QHash<QString, QActionGroup *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QActionGroup *ritual_map_get_QHash_QString_QActionGroup_ptr(
    const QHash<QString, QActionGroup *> *self,
    const QString *key) {
  return self->value(*key);
}

//  QHash<QString, QActionGroup *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QString_QActionGroup_ptr(QHash<QString, QActionGroup *> *self) {
  delete self;
}
#endif  // QT_CONFIG(action)
#endif  // QT_CONFIG(action)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(action)
#if QT_CONFIG(action)

//  the QMetaType of QHash<QString, QActionGroup *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QString_QActionGroup_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QString, QActionGroup *>>());
}

//  the QMetaAssociation of QHash<QString, QActionGroup *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QString_QActionGroup_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QString, QActionGroup *>>());
}

#endif  // QT_CONFIG(action)
#endif  // QT_CONFIG(action)
