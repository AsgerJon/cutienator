//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qbarcategoryaxis.h, Qt 6.12.0. Changes made here are lost, save
//  the look at some properties ('cuteChecked'), written by hand on
//  2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtGraphs/qgraphsglobal.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qbarcategoryaxis.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QBarCategoryAxis that Python can take functions over in. Every QBarCategoryAxis
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQBarCategoryAxisCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBarCategoryAxisCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBarCategoryAxisCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarCategoryAxisCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarCategoryAxisCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarCategoryAxisCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarCategoryAxisCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarCategoryAxisCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQBarCategoryAxis : public QBarCategoryAxis {
public:
  using QBarCategoryAxis::QBarCategoryAxis;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK13QAbstractAxis4typeEv")) {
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

  //  AxisType QBarCategoryAxis::type() const
  QAbstractAxis::AxisType type() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQBarCategoryAxisCall0 cuteCall = reinterpret_cast<CuteQBarCategoryAxisCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractAxis::AxisType>(cuteGiven);
    }
    return QBarCategoryAxis::type();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQBarCategoryAxisCall1 cuteCall = reinterpret_cast<CuteQBarCategoryAxisCall1>(taken[1]);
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
      CuteQBarCategoryAxisCall2 cuteCall = reinterpret_cast<CuteQBarCategoryAxisCall2>(taken[2]);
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
      CuteQBarCategoryAxisCall3 cuteCall = reinterpret_cast<CuteQBarCategoryAxisCall3>(taken[3]);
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
      CuteQBarCategoryAxisCall4 cuteCall = reinterpret_cast<CuteQBarCategoryAxisCall4>(taken[4]);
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
      CuteQBarCategoryAxisCall5 cuteCall = reinterpret_cast<CuteQBarCategoryAxisCall5>(taken[5]);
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
      CuteQBarCategoryAxisCall6 cuteCall = reinterpret_cast<CuteQBarCategoryAxisCall6>(taken[6]);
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
      CuteQBarCategoryAxisCall7 cuteCall = reinterpret_cast<CuteQBarCategoryAxisCall7>(taken[7]);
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
  //  By hand on 2026-12-23 (the ledger's P250): what asks the cute class
  //  before Qt reads or writes some properties, and the list of these; see
  //  'cuteCheckedProperty' of cute_slot_object.
  bool (*cuteChecked)(QObject *, const void *, QMetaObject::Call, int,
                      void **) = nullptr;
  const void *cuteCheckedList = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QBarCategoryAxis::metaObject();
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
    //  By hand on 2026-12-23: that function and its list, and each read
    //  and write of a property handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757467) {
      cuteChecked = reinterpret_cast<bool (*)(
          QObject *, const void *, QMetaObject::Call, int, void **)>(
          cuteArguments[0]);
      cuteCheckedList = cuteArguments[1];
      return 1;
    }
    if (cuteChecked
        && cuteChecked(this, cuteCheckedList, cuteKind, cuteIndex,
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
    return QBarCategoryAxis::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QBarCategoryAxis::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QBarCategoryAxis10metaObjectEv(
    const QBarCategoryAxis *self) {
  return self->metaObject();
}

//  void *QBarCategoryAxis::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QBarCategoryAxis11qt_metacastEPKc(
    QBarCategoryAxis *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QBarCategoryAxis::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QBarCategoryAxis11qt_metacallEN11QMetaObject4CallEiPPv(
    QBarCategoryAxis *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QBarCategoryAxis::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QBarCategoryAxis2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QBarCategoryAxis::tr(s, c, n));
}

//  QBarCategoryAxis::QBarCategoryAxis(QObject *parent)
extern "C" Q_DECL_EXPORT
QBarCategoryAxis *ritual_ZN16QBarCategoryAxisC1EP7QObject(QObject *parent) {
  return new CuteQBarCategoryAxis(parent);
}

//  QBarCategoryAxis::~QBarCategoryAxis()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBarCategoryAxisD1Ev(QBarCategoryAxis *self) {
  delete self;
}

//  AxisType QBarCategoryAxis::type() const
extern "C" Q_DECL_EXPORT
QAbstractAxis::AxisType ritual_ZNK16QBarCategoryAxis4typeEv(
    const QBarCategoryAxis *self) {
  return self->type();
}

//  void QBarCategoryAxis::append(const QStringList &categories)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBarCategoryAxis6appendERK5QListI7QStringE(
    QBarCategoryAxis *self,
    const QList<QString> *categories) {
  self->append(*categories);
}

//  void QBarCategoryAxis::append(const QString &category)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBarCategoryAxis6appendERK7QString(
    QBarCategoryAxis *self,
    const QString *category) {
  self->append(*category);
}

//  void QBarCategoryAxis::remove(const QString &category)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBarCategoryAxis6removeERK7QString(
    QBarCategoryAxis *self,
    const QString *category) {
  self->remove(*category);
}

//  void QBarCategoryAxis::remove(qsizetype index)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBarCategoryAxis6removeEx(
    QBarCategoryAxis *self,
    qsizetype index) {
  self->remove(index);
}

//  void QBarCategoryAxis::insert(qsizetype index, const QString &category)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBarCategoryAxis6insertExRK7QString(
    QBarCategoryAxis *self,
    qsizetype index,
    const QString *category) {
  self->insert(index, *category);
}

//  void QBarCategoryAxis::replace(const QString &oldCategory, const QString
//      &newCategory)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBarCategoryAxis7replaceERK7QStringS2_(
    QBarCategoryAxis *self,
    const QString *oldCategory,
    const QString *newCategory) {
  self->replace(*oldCategory, *newCategory);
}

//  void QBarCategoryAxis::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBarCategoryAxis5clearEv(QBarCategoryAxis *self) {
  self->clear();
}

//  QString QBarCategoryAxis::at(qsizetype index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QBarCategoryAxis2atEx(
    const QBarCategoryAxis *self,
    qsizetype index) {
  return new QString(self->at(index));
}

//  void QBarCategoryAxis::setCategories(const QStringList &categories)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBarCategoryAxis13setCategoriesERK5QListI7QStringE(
    QBarCategoryAxis *self,
    const QList<QString> *categories) {
  self->setCategories(*categories);
}

//  QStringList QBarCategoryAxis::categories()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN16QBarCategoryAxis10categoriesEv(
    QBarCategoryAxis *self) {
  return new QList<QString>(self->categories());
}

//  qsizetype QBarCategoryAxis::count() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK16QBarCategoryAxis5countEv(
    const QBarCategoryAxis *self) {
  return self->count();
}

//  void QBarCategoryAxis::setLabelPosition(LabelPosition position)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBarCategoryAxis16setLabelPositionENS_13LabelPositionE(
    QBarCategoryAxis *self,
    QBarCategoryAxis::LabelPosition position) {
  self->setLabelPosition(position);
}

//  LabelPosition QBarCategoryAxis::labelPosition() const
extern "C" Q_DECL_EXPORT
QBarCategoryAxis::LabelPosition ritual_ZNK16QBarCategoryAxis13labelPositionEv(
    const QBarCategoryAxis *self) {
  return self->labelPosition();
}

//  void QBarCategoryAxis::setMin(const QString &minCategory)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBarCategoryAxis6setMinERK7QString(
    QBarCategoryAxis *self,
    const QString *minCategory) {
  self->setMin(*minCategory);
}

//  QString QBarCategoryAxis::min() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QBarCategoryAxis3minEv(const QBarCategoryAxis *self) {
  return new QString(self->min());
}

//  void QBarCategoryAxis::setMax(const QString &maxCategory)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBarCategoryAxis6setMaxERK7QString(
    QBarCategoryAxis *self,
    const QString *maxCategory) {
  self->setMax(*maxCategory);
}

//  QString QBarCategoryAxis::max() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QBarCategoryAxis3maxEv(const QBarCategoryAxis *self) {
  return new QString(self->max());
}

//  void QBarCategoryAxis::setRange(const QString &minCategory, const QString
//      &maxCategory)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBarCategoryAxis8setRangeERK7QStringS2_(
    QBarCategoryAxis *self,
    const QString *minCategory,
    const QString *maxCategory) {
  self->setRange(*minCategory, *maxCategory);
}

//  void QBarCategoryAxis::categoriesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBarCategoryAxis17categoriesChangedEv(
    QBarCategoryAxis *self) {
  self->categoriesChanged();
}

//  void QBarCategoryAxis::minChanged(const QString &min)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBarCategoryAxis10minChangedERK7QString(
    QBarCategoryAxis *self,
    const QString *min) {
  self->minChanged(*min);
}

//  void QBarCategoryAxis::maxChanged(const QString &max)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBarCategoryAxis10maxChangedERK7QString(
    QBarCategoryAxis *self,
    const QString *max) {
  self->maxChanged(*max);
}

//  void QBarCategoryAxis::categoryRangeChanged(const QString &min, const
//      QString &max)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBarCategoryAxis20categoryRangeChangedERK7QStringS2_(
    QBarCategoryAxis *self,
    const QString *min,
    const QString *max) {
  self->categoryRangeChanged(*min, *max);
}

//  void QBarCategoryAxis::countChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBarCategoryAxis12countChangedEv(QBarCategoryAxis *self) {
  self->countChanged();
}

//  void QBarCategoryAxis::labelPositionChanged(LabelPosition position)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QBarCategoryAxis20labelPositionChangedENS_13LabelPositionE(
    QBarCategoryAxis *self,
    QBarCategoryAxis::LabelPosition position) {
  self->labelPositionChanged(position);
}

//  a Python function taken by a CuteQBarCategoryAxis, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QBarCategoryAxis(
    QBarCategoryAxis *self,
    const char *key,
    void *call) {
  return static_cast<CuteQBarCategoryAxis *>(self)->take(key, call);
}

//  the method list moc wrote for QBarCategoryAxis, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QBarCategoryAxis() {
  return &QBarCategoryAxis::staticMetaObject;
}

//  AxisType QBarCategoryAxis::type() const
extern "C" Q_DECL_EXPORT
QAbstractAxis::AxisType ritual_own_ZNK16QBarCategoryAxis4typeEv(
    const QBarCategoryAxis *self) {
  return self->QBarCategoryAxis::type();
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))
