//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qdatawidgetmapper.h, Qt 6.12.0. Changes made here are lost,
//  save what 'setItemDelegate' does after Qt's own, written by hand on
//  2026-12-23, and 'setModel', written by hand on 2026-12-24, and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(datawidgetmapper)
#if QT_CONFIG(datawidgetmapper)
#include <QtWidgets/qdatawidgetmapper.h>
#include <QtCore/qstring.h>
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qstringlistmodel.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtWidgets/qstyleditemdelegate.h>

//  A QDataWidgetMapper that Python can take functions over in. Every QDataWidgetMapper
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(datawidgetmapper)
typedef void (*CuteQDataWidgetMapperCall0)(const void *, int, int *);
#endif  // QT_CONFIG(datawidgetmapper)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDataWidgetMapperCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDataWidgetMapperCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDataWidgetMapperCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDataWidgetMapperCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDataWidgetMapperCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDataWidgetMapperCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDataWidgetMapperCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDataWidgetMapper : public QDataWidgetMapper {
public:
  using QDataWidgetMapper::QDataWidgetMapper;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(datawidgetmapper)
    if (!std::strcmp(key, "_ZN17QDataWidgetMapper15setCurrentIndexEi")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(datawidgetmapper)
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

#if QT_CONFIG(datawidgetmapper)
  //  void QDataWidgetMapper::setCurrentIndex(int index)
  void setCurrentIndex(int index) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDataWidgetMapperCall0 cuteCall = reinterpret_cast<CuteQDataWidgetMapperCall0>(taken[0]);
      cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return;
    }
    QDataWidgetMapper::setCurrentIndex(index);
  }
#endif  // QT_CONFIG(datawidgetmapper)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDataWidgetMapperCall1 cuteCall = reinterpret_cast<CuteQDataWidgetMapperCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDataWidgetMapperCall2 cuteCall = reinterpret_cast<CuteQDataWidgetMapperCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDataWidgetMapperCall3 cuteCall = reinterpret_cast<CuteQDataWidgetMapperCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDataWidgetMapperCall4 cuteCall = reinterpret_cast<CuteQDataWidgetMapperCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDataWidgetMapperCall5 cuteCall = reinterpret_cast<CuteQDataWidgetMapperCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDataWidgetMapperCall6 cuteCall = reinterpret_cast<CuteQDataWidgetMapperCall6>(taken[6]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDataWidgetMapperCall7 cuteCall = reinterpret_cast<CuteQDataWidgetMapperCall7>(taken[7]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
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
    return cuteClassMeta ? cuteClassMeta : QDataWidgetMapper::metaObject();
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
    return QDataWidgetMapper::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDataWidgetMapper::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QDataWidgetMapper10metaObjectEv(
    const QDataWidgetMapper *self) {
  return self->metaObject();
}

//  void *QDataWidgetMapper::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QDataWidgetMapper11qt_metacastEPKc(
    QDataWidgetMapper *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDataWidgetMapper::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QDataWidgetMapper11qt_metacallEN11QMetaObject4CallEiPPv(
    QDataWidgetMapper *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDataWidgetMapper::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QDataWidgetMapper2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDataWidgetMapper::tr(s, c, n));
}

//  QDataWidgetMapper::QDataWidgetMapper(QObject *parent)
extern "C" Q_DECL_EXPORT
QDataWidgetMapper *ritual_ZN17QDataWidgetMapperC1EP7QObject(
    QObject *parent) {
  return new CuteQDataWidgetMapper(parent);
}

//  QDataWidgetMapper::~QDataWidgetMapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDataWidgetMapperD1Ev(QDataWidgetMapper *self) {
  delete self;
}

//  void QDataWidgetMapper::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDataWidgetMapper8setModelEP18QAbstractItemModel(
    QDataWidgetMapper *self,
    QAbstractItemModel *model) {
  //  By hand on 2026-12-24 (the ledger's P272): with none Qt asked what is
  //  not there. As one goes it takes the empty model it began with again.
  if (!model) {
    QStringListModel none;
    self->setModel(&none);
    return;
  }
  self->setModel(model);
}

//  QAbstractItemModel *QDataWidgetMapper::model() const
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZNK17QDataWidgetMapper5modelEv(
    const QDataWidgetMapper *self) {
  return self->model();
}

//  void QDataWidgetMapper::setItemDelegate(QAbstractItemDelegate *delegate)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDataWidgetMapper15setItemDelegateEP21QAbstractItemDelegate(
    QDataWidgetMapper *self,
    QAbstractItemDelegate *delegate) {
  self->setItemDelegate(delegate);
  //  By hand on 2026-12-23 (the ledger's P251): Qt reads through the
  //  address of a delegate that is gone. The mapper gets one as it was
  //  made with.
  if (delegate)
    QObject::connect(
        delegate, &QObject::destroyed, self,
        [self, delegate] {
          if (self->itemDelegate() == delegate)
            self->setItemDelegate(new QStyledItemDelegate(self));
        },
        Qt::DirectConnection);
}

//  QAbstractItemDelegate *QDataWidgetMapper::itemDelegate() const
extern "C" Q_DECL_EXPORT
QAbstractItemDelegate *ritual_ZNK17QDataWidgetMapper12itemDelegateEv(
    const QDataWidgetMapper *self) {
  return self->itemDelegate();
}

//  void QDataWidgetMapper::setRootIndex(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDataWidgetMapper12setRootIndexERK11QModelIndex(
    QDataWidgetMapper *self,
    const QModelIndex *index) {
  self->setRootIndex(*index);
}

//  QModelIndex QDataWidgetMapper::rootIndex() const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK17QDataWidgetMapper9rootIndexEv(
    const QDataWidgetMapper *self) {
  return new QModelIndex(self->rootIndex());
}

//  void QDataWidgetMapper::setOrientation(Qt::Orientation aOrientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDataWidgetMapper14setOrientationEN2Qt11OrientationE(
    QDataWidgetMapper *self,
    Qt::Orientation aOrientation) {
  self->setOrientation(aOrientation);
}

//  Qt::Orientation QDataWidgetMapper::orientation() const
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_ZNK17QDataWidgetMapper11orientationEv(
    const QDataWidgetMapper *self) {
  return self->orientation();
}

//  void QDataWidgetMapper::setSubmitPolicy(SubmitPolicy policy)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDataWidgetMapper15setSubmitPolicyENS_12SubmitPolicyE(
    QDataWidgetMapper *self,
    QDataWidgetMapper::SubmitPolicy policy) {
  self->setSubmitPolicy(policy);
}

//  SubmitPolicy QDataWidgetMapper::submitPolicy() const
extern "C" Q_DECL_EXPORT
QDataWidgetMapper::SubmitPolicy ritual_ZNK17QDataWidgetMapper12submitPolicyEv(
    const QDataWidgetMapper *self) {
  return self->submitPolicy();
}

//  void QDataWidgetMapper::addMapping(QWidget *widget, int section)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDataWidgetMapper10addMappingEP7QWidgeti(
    QDataWidgetMapper *self,
    QWidget *widget,
    int section) {
  self->addMapping(widget, section);
}

//  void QDataWidgetMapper::addMapping(QWidget *widget, int section, const
//      QByteArray &propertyName)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDataWidgetMapper10addMappingEP7QWidgetiRK10QByteArray(
    QDataWidgetMapper *self,
    QWidget *widget,
    int section,
    const QByteArray *propertyName) {
  self->addMapping(widget, section, *propertyName);
}

//  void QDataWidgetMapper::removeMapping(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDataWidgetMapper13removeMappingEP7QWidget(
    QDataWidgetMapper *self,
    QWidget *widget) {
  self->removeMapping(widget);
}

//  int QDataWidgetMapper::mappedSection(QWidget *widget) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QDataWidgetMapper13mappedSectionEP7QWidget(
    const QDataWidgetMapper *self,
    QWidget *widget) {
  return self->mappedSection(widget);
}

//  QByteArray QDataWidgetMapper::mappedPropertyName(QWidget *widget) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK17QDataWidgetMapper18mappedPropertyNameEP7QWidget(
    const QDataWidgetMapper *self,
    QWidget *widget) {
  return new QByteArray(self->mappedPropertyName(widget));
}

//  QWidget *QDataWidgetMapper::mappedWidgetAt(int section) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK17QDataWidgetMapper14mappedWidgetAtEi(
    const QDataWidgetMapper *self,
    int section) {
  return self->mappedWidgetAt(section);
}

//  void QDataWidgetMapper::clearMapping()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDataWidgetMapper12clearMappingEv(QDataWidgetMapper *self) {
  self->clearMapping();
}

//  int QDataWidgetMapper::currentIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QDataWidgetMapper12currentIndexEv(
    const QDataWidgetMapper *self) {
  return self->currentIndex();
}

//  void QDataWidgetMapper::revert()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDataWidgetMapper6revertEv(QDataWidgetMapper *self) {
  self->revert();
}

//  bool QDataWidgetMapper::submit()
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QDataWidgetMapper6submitEv(QDataWidgetMapper *self) {
  return self->submit();
}

//  void QDataWidgetMapper::toFirst()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDataWidgetMapper7toFirstEv(QDataWidgetMapper *self) {
  self->toFirst();
}

//  void QDataWidgetMapper::toLast()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDataWidgetMapper6toLastEv(QDataWidgetMapper *self) {
  self->toLast();
}

//  void QDataWidgetMapper::toNext()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDataWidgetMapper6toNextEv(QDataWidgetMapper *self) {
  self->toNext();
}

//  void QDataWidgetMapper::toPrevious()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDataWidgetMapper10toPreviousEv(QDataWidgetMapper *self) {
  self->toPrevious();
}

//  void QDataWidgetMapper::setCurrentIndex(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDataWidgetMapper15setCurrentIndexEi(
    QDataWidgetMapper *self,
    int index) {
  self->setCurrentIndex(index);
}

//  void QDataWidgetMapper::setCurrentModelIndex(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDataWidgetMapper20setCurrentModelIndexERK11QModelIndex(
    QDataWidgetMapper *self,
    const QModelIndex *index) {
  self->setCurrentModelIndex(*index);
}

//  void QDataWidgetMapper::currentIndexChanged(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDataWidgetMapper19currentIndexChangedEi(
    QDataWidgetMapper *self,
    int index) {
  self->currentIndexChanged(index);
}

//  a Python function taken by a CuteQDataWidgetMapper, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDataWidgetMapper(
    QDataWidgetMapper *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDataWidgetMapper *>(self)->take(key, call);
}

//  the method list moc wrote for QDataWidgetMapper, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDataWidgetMapper() {
  return &QDataWidgetMapper::staticMetaObject;
}

//  void QDataWidgetMapper::setCurrentIndex(int index)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QDataWidgetMapper15setCurrentIndexEi(
    QDataWidgetMapper *self,
    int index) {
  self->QDataWidgetMapper::setCurrentIndex(index);
}

#endif  // QT_CONFIG(datawidgetmapper)
#endif  // QT_CONFIG(datawidgetmapper)
