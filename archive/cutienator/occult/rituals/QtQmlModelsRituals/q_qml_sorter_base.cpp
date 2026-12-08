//  Written by hand on 2026-11-25 from
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlsorterbase_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  QQmlSorterBase is abstract ('compare' is pure virtual), so it gets
//  no constructor and no Cute class: the sorters built on it (as
//  QQmlFunctionSorter) are made with theirs. 'compare' is called
//  through the object. Not written: 'qt_metacast'.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/private/qqmlsorterbase_p.h>
#include <QtCore/qstring.h>
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qcompare.h>

//  const QMetaObject *QQmlSorterBase::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QQmlSorterBase10metaObjectEv(
    const QQmlSorterBase *self) {
  return self->metaObject();
}

//  QString QQmlSorterBase::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QQmlSorterBase2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlSorterBase::tr(s, c, n));
}

//  QQmlSorterBase::~QQmlSorterBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlSorterBaseD1Ev(QQmlSorterBase *self) {
  delete self;
}

//  bool QQmlSorterBase::enabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QQmlSorterBase7enabledEv(const QQmlSorterBase *self) {
  return self->enabled();
}

//  void QQmlSorterBase::setEnabled(const bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlSorterBase10setEnabledEb(
    QQmlSorterBase *self,
    bool enabled) {
  self->setEnabled(enabled);
}

//  Qt::SortOrder QQmlSorterBase::sortOrder() const
extern "C" Q_DECL_EXPORT
Qt::SortOrder ritual_ZNK14QQmlSorterBase9sortOrderEv(
    const QQmlSorterBase *self) {
  return self->sortOrder();
}

//  void QQmlSorterBase::setSortOrder(const Qt::SortOrder sortOrder)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlSorterBase12setSortOrderEN2Qt9SortOrderE(
    QQmlSorterBase *self,
    Qt::SortOrder sortOrder) {
  self->setSortOrder(sortOrder);
}

//  int QQmlSorterBase::priority() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QQmlSorterBase8priorityEv(const QQmlSorterBase *self) {
  return self->priority();
}

//  void QQmlSorterBase::setPriority(const int priority)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlSorterBase11setPriorityEi(
    QQmlSorterBase *self,
    int priority) {
  self->setPriority(priority);
}

//  int QQmlSorterBase::column() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QQmlSorterBase6columnEv(const QQmlSorterBase *self) {
  return self->column();
}

//  void QQmlSorterBase::setColumn(const int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlSorterBase9setColumnEi(
    QQmlSorterBase *self,
    int column) {
  self->setColumn(column);
}

//  QPartialOrdering QQmlSorterBase::compare(const QModelIndex &a0, const
//      QModelIndex &a1, const QQmlSortFilterProxyModel *a2) const
extern "C" Q_DECL_EXPORT
QPartialOrdering *ritual_ZNK14QQmlSorterBase7compareERK11QModelIndexS2_PK24QQmlSortFilterProxyModel(
    const QQmlSorterBase *self,
    const QModelIndex *a0,
    const QModelIndex *a1,
    const QQmlSortFilterProxyModel *a2) {
  return new QPartialOrdering(self->compare(*a0, *a1, a2));
}

//  void QQmlSorterBase::update(const QQmlSortFilterProxyModel *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlSorterBase6updateEPK24QQmlSortFilterProxyModel(
    QQmlSorterBase *self,
    const QQmlSortFilterProxyModel *a0) {
  self->update(a0);
}

//  void QQmlSorterBase::enabledChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlSorterBase14enabledChangedEv(QQmlSorterBase *self) {
  self->enabledChanged();
}

//  void QQmlSorterBase::sortOrderChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlSorterBase16sortOrderChangedEv(QQmlSorterBase *self) {
  self->sortOrderChanged();
}

//  void QQmlSorterBase::priorityChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlSorterBase15priorityChangedEv(QQmlSorterBase *self) {
  self->priorityChanged();
}

//  void QQmlSorterBase::columnChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlSorterBase13columnChangedEv(QQmlSorterBase *self) {
  self->columnChanged();
}

//  void QQmlSorterBase::invalidateModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlSorterBase15invalidateModelEv(QQmlSorterBase *self) {
  self->invalidateModel();
}

//  void QQmlSorterBase::invalidateCache(QQmlSorterBase *filter)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlSorterBase15invalidateCacheEPS_(
    QQmlSorterBase *self,
    QQmlSorterBase *filter) {
  self->invalidateCache(filter);
}

//  void QQmlSorterBase::invalidate(bool updateCache)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlSorterBase10invalidateEb(
    QQmlSorterBase *self,
    bool updateCache) {
  self->invalidate(updateCache);
}

//  QQmlSorterBasePrivate *QQmlSorterBase::d_func()
extern "C" Q_DECL_EXPORT
QQmlSorterBasePrivate *ritual_ZN14QQmlSorterBase6d_funcEv(
    QQmlSorterBase *self) {
  return self->d_func();
}

//  const QQmlSorterBasePrivate *QQmlSorterBase::d_func() const
extern "C" Q_DECL_EXPORT
const QQmlSorterBasePrivate *ritual_ZNK14QQmlSorterBase6d_funcEv(
    const QQmlSorterBase *self) {
  return self->d_func();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QQmlSorterBase that Python can take functions over in. Every QQmlSorterBase
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QPartialOrdering * (*CuteQQmlSorterBaseCall0)(const void *, const QModelIndex *, const QModelIndex *, const QQmlSortFilterProxyModel *, int *);
typedef void (*CuteQQmlSorterBaseCall1)(const void *, const QQmlSortFilterProxyModel *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlSorterBaseCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlSorterBaseCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlSorterBaseCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlSorterBaseCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlSorterBaseCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlSorterBaseCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlSorterBaseCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQmlSorterBase : public QQmlSorterBase {
public:
  using QQmlSorterBase::QQmlSorterBase;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK14QQmlSorterBase7compareERK11QModelIndexS2_PK24QQmlSortFilterProxyModel")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQmlSorterBase6updateEPK24QQmlSortFilterProxyModel")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QPartialOrdering QQmlSorterBase::compare(const QModelIndex &a0, const
  //      QModelIndex &a1, const QQmlSortFilterProxyModel *a2) const
  QPartialOrdering compare(
      const QModelIndex &a0,
      const QModelIndex &a1,
      const QQmlSortFilterProxyModel *a2) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlSorterBaseCall0 call = reinterpret_cast<CuteQQmlSorterBaseCall0>(taken[0]);
      const QPartialOrdering * given = call(this, &a0, &a1, a2, &handled);
      if (handled && given) return *given;
    }
    return QPartialOrdering::Unordered;
  }

  //  void QQmlSorterBase::update(const QQmlSortFilterProxyModel *a0)
  void update(const QQmlSortFilterProxyModel *a0) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlSorterBaseCall1 call = reinterpret_cast<CuteQQmlSorterBaseCall1>(taken[1]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQmlSorterBase::update(a0);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlSorterBaseCall2 call = reinterpret_cast<CuteQQmlSorterBaseCall2>(taken[2]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlSorterBaseCall3 call = reinterpret_cast<CuteQQmlSorterBaseCall3>(taken[3]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlSorterBaseCall4 call = reinterpret_cast<CuteQQmlSorterBaseCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlSorterBaseCall5 call = reinterpret_cast<CuteQQmlSorterBaseCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlSorterBaseCall6 call = reinterpret_cast<CuteQQmlSorterBaseCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQmlSorterBaseCall7 call = reinterpret_cast<CuteQQmlSorterBaseCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlSorterBaseCall8 call = reinterpret_cast<CuteQQmlSorterBaseCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QQmlSorterBase::metaObject();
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
    return QQmlSorterBase::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  QQmlSorterBase::QQmlSorterBase(QQmlSorterBasePrivate *privObj, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QQmlSorterBase *ritual_ZN14QQmlSorterBaseC1EP21QQmlSorterBasePrivateP7QObject(
    QQmlSorterBasePrivate *privObj,
    QObject *parent) {
  return new CuteQQmlSorterBase(privObj, parent);
}

//  a Python function taken by a CuteQQmlSorterBase, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlSorterBase(
    QQmlSorterBase *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlSorterBase *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlSorterBase, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlSorterBase() {
  return &QQmlSorterBase::staticMetaObject;
}

//  void QQmlSorterBase::update(const QQmlSortFilterProxyModel *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QQmlSorterBase6updateEPK24QQmlSortFilterProxyModel(
    QQmlSorterBase *self,
    const QQmlSortFilterProxyModel *a0) {
  self->QQmlSorterBase::update(a0);
}

//  QList<QQmlSorterBase *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlSorterBase *> *ritual_list_make_QQmlSorterBase_ptr() {
  return new QList<QQmlSorterBase *>();
}

//  void QList<QQmlSorterBase *>::append(const QQmlSorterBase * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlSorterBase_ptr(
    QList<QQmlSorterBase *> *self,
    QQmlSorterBase *element) {
  self->append(element);
}

//  qsizetype QList<QQmlSorterBase *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlSorterBase_ptr(
    const QList<QQmlSorterBase *> *self) {
  return self->size();
}

//  const QQmlSorterBase * &QList<QQmlSorterBase *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlSorterBase *ritual_list_at_QQmlSorterBase_ptr(
    const QList<QQmlSorterBase *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQmlSorterBase *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlSorterBase_ptr(QList<QQmlSorterBase *> *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  void *QQmlSorterBase::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QQmlSorterBase11qt_metacastEPKc(
    QQmlSorterBase *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlSorterBase::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QQmlSorterBase11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlSorterBase *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  void QQmlSorterBase::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlSorterBase24qt_qmlMarker_uncreatableEv(
    QQmlSorterBase *self) {
  self->qt_qmlMarker_uncreatable();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  the QMetaType of QList<QQmlSorterBase *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlSorterBase_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQmlSorterBase *>>());
}

//  the QMetaSequence of QList<QQmlSorterBase *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlSorterBase_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlSorterBase *>>());
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
