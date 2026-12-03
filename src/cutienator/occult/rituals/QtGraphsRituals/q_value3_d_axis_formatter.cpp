//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qvalue3daxisformatter.h, Qt 6.12.0. Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qvalue3daxisformatter.h>
#include <QtCore/qstring.h>
#include <QtCore/qlocale.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QList>

//  Only a class built on QValue3DAxisFormatter may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQValue3DAxisFormatter : QValue3DAxisFormatter {
  using QValue3DAxisFormatter::createNewInstance;
  using QValue3DAxisFormatter::recalculate;
  using QValue3DAxisFormatter::stringForValue;
  using QValue3DAxisFormatter::positionAt;
  using QValue3DAxisFormatter::valueAt;
  using QValue3DAxisFormatter::populateCopy;
};

//  A QValue3DAxisFormatter that Python can take functions over in. Every QValue3DAxisFormatter
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQValue3DAxisFormatterCall0)(const void *, int *);
typedef void (*CuteQValue3DAxisFormatterCall1)(const void *, int *);
typedef QString * (*CuteQValue3DAxisFormatterCall2)(const void *, qreal, const QString *, int *);
typedef float (*CuteQValue3DAxisFormatterCall3)(const void *, float, int *);
typedef float (*CuteQValue3DAxisFormatterCall4)(const void *, float, int *);
typedef void (*CuteQValue3DAxisFormatterCall5)(const void *, QValue3DAxisFormatter *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQValue3DAxisFormatterCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQValue3DAxisFormatterCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQValue3DAxisFormatterCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQValue3DAxisFormatterCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQValue3DAxisFormatterCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQValue3DAxisFormatterCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQValue3DAxisFormatterCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQValue3DAxisFormatter : public QValue3DAxisFormatter {
public:
  using QValue3DAxisFormatter::QValue3DAxisFormatter;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK21QValue3DAxisFormatter17createNewInstanceEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QValue3DAxisFormatter11recalculateEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QValue3DAxisFormatter14stringForValueEdRK7QString")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QValue3DAxisFormatter10positionAtEf")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QValue3DAxisFormatter7valueAtEf")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QValue3DAxisFormatter12populateCopyERS_")) {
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

  //  QValue3DAxisFormatter *QValue3DAxisFormatter::createNewInstance()
  //      const
  QValue3DAxisFormatter *createNewInstance() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQValue3DAxisFormatterCall0 call = reinterpret_cast<CuteQValue3DAxisFormatterCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QValue3DAxisFormatter *>(given);
    }
    return QValue3DAxisFormatter::createNewInstance();
  }

  //  void QValue3DAxisFormatter::recalculate()
  void recalculate() override {
    if (taken[1]) {
      int handled = 0;
      CuteQValue3DAxisFormatterCall1 call = reinterpret_cast<CuteQValue3DAxisFormatterCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QValue3DAxisFormatter::recalculate();
  }

  //  QString QValue3DAxisFormatter::stringForValue(qreal value, const
  //      QString &format)
  QString stringForValue(qreal value, const QString &format) override {
    if (taken[2]) {
      int handled = 0;
      CuteQValue3DAxisFormatterCall2 call = reinterpret_cast<CuteQValue3DAxisFormatterCall2>(taken[2]);
      QString * given = call(this, value, &format, &handled);
      if (handled && given) {
        QString back(*given);
        delete given;
        return back;
      }
    }
    return QValue3DAxisFormatter::stringForValue(value, format);
  }

  //  float QValue3DAxisFormatter::positionAt(float value) const
  float positionAt(float value) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQValue3DAxisFormatterCall3 call = reinterpret_cast<CuteQValue3DAxisFormatterCall3>(taken[3]);
      float given = call(this, value, &handled);
      if (handled) return given;
    }
    return QValue3DAxisFormatter::positionAt(value);
  }

  //  float QValue3DAxisFormatter::valueAt(float position) const
  float valueAt(float position) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQValue3DAxisFormatterCall4 call = reinterpret_cast<CuteQValue3DAxisFormatterCall4>(taken[4]);
      float given = call(this, position, &handled);
      if (handled) return given;
    }
    return QValue3DAxisFormatter::valueAt(position);
  }

  //  void QValue3DAxisFormatter::populateCopy(QValue3DAxisFormatter &copy)
  void populateCopy(QValue3DAxisFormatter &copy) override {
    if (taken[5]) {
      int handled = 0;
      CuteQValue3DAxisFormatterCall5 call = reinterpret_cast<CuteQValue3DAxisFormatterCall5>(taken[5]);
      call(this, &copy, &handled);
      if (handled) return;
    }
    QValue3DAxisFormatter::populateCopy(copy);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQValue3DAxisFormatterCall6 call = reinterpret_cast<CuteQValue3DAxisFormatterCall6>(taken[6]);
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
      CuteQValue3DAxisFormatterCall7 call = reinterpret_cast<CuteQValue3DAxisFormatterCall7>(taken[7]);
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
      CuteQValue3DAxisFormatterCall8 call = reinterpret_cast<CuteQValue3DAxisFormatterCall8>(taken[8]);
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
      CuteQValue3DAxisFormatterCall9 call = reinterpret_cast<CuteQValue3DAxisFormatterCall9>(taken[9]);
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
      CuteQValue3DAxisFormatterCall10 call = reinterpret_cast<CuteQValue3DAxisFormatterCall10>(taken[10]);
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
      CuteQValue3DAxisFormatterCall11 call = reinterpret_cast<CuteQValue3DAxisFormatterCall11>(taken[11]);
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
      CuteQValue3DAxisFormatterCall12 call = reinterpret_cast<CuteQValue3DAxisFormatterCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : QValue3DAxisFormatter::metaObject();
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
    return QValue3DAxisFormatter::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QValue3DAxisFormatter::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QValue3DAxisFormatter10metaObjectEv(
    const QValue3DAxisFormatter *self) {
  return self->metaObject();
}

//  void *QValue3DAxisFormatter::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QValue3DAxisFormatter11qt_metacastEPKc(
    QValue3DAxisFormatter *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QValue3DAxisFormatter::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QValue3DAxisFormatter11qt_metacallEN11QMetaObject4CallEiPPv(
    QValue3DAxisFormatter *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QValue3DAxisFormatter::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QValue3DAxisFormatter2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QValue3DAxisFormatter::tr(s, c, n));
}

//  QValue3DAxisFormatterPrivate *QValue3DAxisFormatter::d_func()
extern "C" Q_DECL_EXPORT
QValue3DAxisFormatterPrivate *ritual_ZN21QValue3DAxisFormatter6d_funcEv(
    QValue3DAxisFormatter *self) {
  return self->d_func();
}

//  const QValue3DAxisFormatterPrivate *QValue3DAxisFormatter::d_func() const
extern "C" Q_DECL_EXPORT
const QValue3DAxisFormatterPrivate *ritual_ZNK21QValue3DAxisFormatter6d_funcEv(
    const QValue3DAxisFormatter *self) {
  return self->d_func();
}

//  QValue3DAxisFormatter::QValue3DAxisFormatter(QValue3DAxisFormatterPrivate
//      &d, QObject *parent)
extern "C" Q_DECL_EXPORT
QValue3DAxisFormatter *ritual_ZN21QValue3DAxisFormatterC1ER28QValue3DAxisFormatterPrivateP7QObject(
    QValue3DAxisFormatterPrivate *d,
    QObject *parent) {
  return new CuteQValue3DAxisFormatter(*d, parent);
}

//  QValue3DAxisFormatter::QValue3DAxisFormatter(QObject *parent)
extern "C" Q_DECL_EXPORT
QValue3DAxisFormatter *ritual_ZN21QValue3DAxisFormatterC1EP7QObject(
    QObject *parent) {
  return new CuteQValue3DAxisFormatter(parent);
}

//  QValue3DAxisFormatter::~QValue3DAxisFormatter()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QValue3DAxisFormatterD1Ev(QValue3DAxisFormatter *self) {
  delete self;
}

//  void QValue3DAxisFormatter::markDirtyNoLabelChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QValue3DAxisFormatter22markDirtyNoLabelChangeEv(
    QValue3DAxisFormatter *self) {
  self->markDirtyNoLabelChange();
}

//  void QValue3DAxisFormatter::setAllowNegatives(bool allow)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QValue3DAxisFormatter17setAllowNegativesEb(
    QValue3DAxisFormatter *self,
    bool allow) {
  self->setAllowNegatives(allow);
}

//  bool QValue3DAxisFormatter::allowNegatives() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QValue3DAxisFormatter14allowNegativesEv(
    const QValue3DAxisFormatter *self) {
  return self->allowNegatives();
}

//  void QValue3DAxisFormatter::setAllowZero(bool allow)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QValue3DAxisFormatter12setAllowZeroEb(
    QValue3DAxisFormatter *self,
    bool allow) {
  self->setAllowZero(allow);
}

//  bool QValue3DAxisFormatter::allowZero() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QValue3DAxisFormatter9allowZeroEv(
    const QValue3DAxisFormatter *self) {
  return self->allowZero();
}

//  void QValue3DAxisFormatter::setAxis(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QValue3DAxisFormatter7setAxisEP12QValue3DAxis(
    QValue3DAxisFormatter *self,
    QValue3DAxis *axis) {
  self->setAxis(axis);
}

//  QValue3DAxisFormatter *QValue3DAxisFormatter::createNewInstance() const
extern "C" Q_DECL_EXPORT
QValue3DAxisFormatter *ritual_ZNK21QValue3DAxisFormatter17createNewInstanceEv(
    const QValue3DAxisFormatter *self) {
  return self->createNewInstance();
}

//  void QValue3DAxisFormatter::recalculate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QValue3DAxisFormatter11recalculateEv(
    QValue3DAxisFormatter *self) {
  self->recalculate();
}

//  QString QValue3DAxisFormatter::stringForValue(qreal value, const QString
//      &format)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QValue3DAxisFormatter14stringForValueEdRK7QString(
    QValue3DAxisFormatter *self,
    qreal value,
    const QString *format) {
  return new QString(self->stringForValue(value, *format));
}

//  float QValue3DAxisFormatter::positionAt(float value) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK21QValue3DAxisFormatter10positionAtEf(
    const QValue3DAxisFormatter *self,
    float value) {
  return self->positionAt(value);
}

//  float QValue3DAxisFormatter::valueAt(float position) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK21QValue3DAxisFormatter7valueAtEf(
    const QValue3DAxisFormatter *self,
    float position) {
  return self->valueAt(position);
}

//  void QValue3DAxisFormatter::populateCopy(QValue3DAxisFormatter &copy)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QValue3DAxisFormatter12populateCopyERS_(
    QValue3DAxisFormatter *self,
    QValue3DAxisFormatter *copy) {
  self->populateCopy(*copy);
}

//  void QValue3DAxisFormatter::markDirty(bool labelsChange)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QValue3DAxisFormatter9markDirtyEb(
    QValue3DAxisFormatter *self,
    bool labelsChange) {
  self->markDirty(labelsChange);
}

//  QValue3DAxis *QValue3DAxisFormatter::axis() const
extern "C" Q_DECL_EXPORT
QValue3DAxis *ritual_ZNK21QValue3DAxisFormatter4axisEv(
    const QValue3DAxisFormatter *self) {
  return self->axis();
}

//  const QList<float> &QValue3DAxisFormatter::gridPositions() const
extern "C" Q_DECL_EXPORT
const QList<float> *ritual_ZNKR21QValue3DAxisFormatter13gridPositionsEv(
    const QValue3DAxisFormatter *self) {
  return &(self->gridPositions());
}

//  void QValue3DAxisFormatter::setGridPoitions(QList<float> gridPositions)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QValue3DAxisFormatter15setGridPoitionsE5QListIfE(
    QValue3DAxisFormatter *self,
    const QList<float> *gridPositions) {
  self->setGridPoitions(*gridPositions);
}

//  const QList<float> &QValue3DAxisFormatter::subGridPositions() const
extern "C" Q_DECL_EXPORT
const QList<float> *ritual_ZNKR21QValue3DAxisFormatter16subGridPositionsEv(
    const QValue3DAxisFormatter *self) {
  return &(self->subGridPositions());
}

//  void QValue3DAxisFormatter::setSubGridPositions(QList<float>
//      subGridPositions)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QValue3DAxisFormatter19setSubGridPositionsE5QListIfE(
    QValue3DAxisFormatter *self,
    const QList<float> *subGridPositions) {
  self->setSubGridPositions(*subGridPositions);
}

//  const QList<float> &QValue3DAxisFormatter::labelPositions() const
extern "C" Q_DECL_EXPORT
const QList<float> *ritual_ZNKR21QValue3DAxisFormatter14labelPositionsEv(
    const QValue3DAxisFormatter *self) {
  return &(self->labelPositions());
}

//  void QValue3DAxisFormatter::setlabelPositions(QList<float>
//      labelPositions)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QValue3DAxisFormatter17setlabelPositionsE5QListIfE(
    QValue3DAxisFormatter *self,
    const QList<float> *labelPositions) {
  self->setlabelPositions(*labelPositions);
}

//  const QStringList &QValue3DAxisFormatter::labelStrings() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNKR21QValue3DAxisFormatter12labelStringsEv(
    const QValue3DAxisFormatter *self) {
  return new QList<QString>(self->labelStrings());
}

//  void QValue3DAxisFormatter::setLabelStrings(QStringList labelStrings)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QValue3DAxisFormatter15setLabelStringsE5QListI7QStringE(
    QValue3DAxisFormatter *self,
    const QList<QString> *labelStrings) {
  self->setLabelStrings(*labelStrings);
}

//  void QValue3DAxisFormatter::setLocale(const QLocale &locale)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QValue3DAxisFormatter9setLocaleERK7QLocale(
    QValue3DAxisFormatter *self,
    const QLocale *locale) {
  self->setLocale(*locale);
}

//  QLocale QValue3DAxisFormatter::locale() const
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZNK21QValue3DAxisFormatter6localeEv(
    const QValue3DAxisFormatter *self) {
  return new QLocale(self->locale());
}

//  a Python function taken by a CuteQValue3DAxisFormatter, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QValue3DAxisFormatter(
    QValue3DAxisFormatter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQValue3DAxisFormatter *>(self)->take(key, call);
}

//  the method list moc wrote for QValue3DAxisFormatter, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QValue3DAxisFormatter() {
  return &QValue3DAxisFormatter::staticMetaObject;
}

//  QValue3DAxisFormatter *QValue3DAxisFormatter::createNewInstance() const
extern "C" Q_DECL_EXPORT
QValue3DAxisFormatter *ritual_own_ZNK21QValue3DAxisFormatter17createNewInstanceEv(
    const QValue3DAxisFormatter *self) {
  return static_cast<const OwnQValue3DAxisFormatter *>(self)->OwnQValue3DAxisFormatter::createNewInstance();
}

//  void QValue3DAxisFormatter::recalculate()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QValue3DAxisFormatter11recalculateEv(
    QValue3DAxisFormatter *self) {
  static_cast<OwnQValue3DAxisFormatter *>(self)->OwnQValue3DAxisFormatter::recalculate();
}

//  QString QValue3DAxisFormatter::stringForValue(qreal value, const QString
//      &format)
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZN21QValue3DAxisFormatter14stringForValueEdRK7QString(
    QValue3DAxisFormatter *self,
    qreal value,
    const QString *format) {
  return new QString(
      static_cast<OwnQValue3DAxisFormatter *>(self)->OwnQValue3DAxisFormatter::stringForValue(
          value,
          *format));
}

//  float QValue3DAxisFormatter::positionAt(float value) const
extern "C" Q_DECL_EXPORT
float ritual_own_ZNK21QValue3DAxisFormatter10positionAtEf(
    const QValue3DAxisFormatter *self,
    float value) {
  return static_cast<const OwnQValue3DAxisFormatter *>(self)->OwnQValue3DAxisFormatter::positionAt(
      value);
}

//  float QValue3DAxisFormatter::valueAt(float position) const
extern "C" Q_DECL_EXPORT
float ritual_own_ZNK21QValue3DAxisFormatter7valueAtEf(
    const QValue3DAxisFormatter *self,
    float position) {
  return static_cast<const OwnQValue3DAxisFormatter *>(self)->OwnQValue3DAxisFormatter::valueAt(
      position);
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  void QValue3DAxisFormatter::populateCopy(QValue3DAxisFormatter &copy)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QValue3DAxisFormatter12populateCopyERS_(
    QValue3DAxisFormatter *self,
    QValue3DAxisFormatter *copy) {
  static_cast<OwnQValue3DAxisFormatter *>(self)->OwnQValue3DAxisFormatter::populateCopy(
      *copy);
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
