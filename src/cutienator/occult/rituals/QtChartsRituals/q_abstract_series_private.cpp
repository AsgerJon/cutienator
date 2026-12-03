//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qabstractseries_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/qabstractseries_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCharts/qlegendmarker.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QAbstractSeriesPrivate that Python can take functions over in. Every QAbstractSeriesPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQAbstractSeriesPrivateCall0)(const void *, int *);
typedef void (*CuteQAbstractSeriesPrivateCall1)(const void *, int *);
typedef void (*CuteQAbstractSeriesPrivateCall2)(const void *, int, ChartTheme *, bool, int *);
typedef void (*CuteQAbstractSeriesPrivateCall3)(const void *, QGraphicsItem *, int *);
typedef void (*CuteQAbstractSeriesPrivateCall4)(const void *, int, int, QEasingCurve *, int *);
typedef const QList<QLegendMarker *> * (*CuteQAbstractSeriesPrivateCall5)(const void *, QLegend *, int *);
typedef int (*CuteQAbstractSeriesPrivateCall6)(const void *, int, int *);
typedef void * (*CuteQAbstractSeriesPrivateCall7)(const void *, int, int *);
typedef void (*CuteQAbstractSeriesPrivateCall8)(const void *, AbstractDomain *, int *);
typedef void (*CuteQAbstractSeriesPrivateCall9)(const void *, ChartPresenter *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractSeriesPrivateCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractSeriesPrivateCall11)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractSeriesPrivateCall12)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractSeriesPrivateCall13)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractSeriesPrivateCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractSeriesPrivateCall15)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractSeriesPrivateCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAbstractSeriesPrivate : public QAbstractSeriesPrivate {
public:
  using QAbstractSeriesPrivate::QAbstractSeriesPrivate;
  void *taken[17] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate16initializeDomainEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate14initializeAxesEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate15initializeThemeEiP10ChartThemeb")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate18initializeGraphicsEP13QGraphicsItem")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate20initializeAnimationsE6QFlagsIN6QChart15AnimationOptionEEiR12QEasingCurve")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate19createLegendMarkersEP7QLegend")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK22QAbstractSeriesPrivate15defaultAxisTypeEN2Qt11OrientationE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK22QAbstractSeriesPrivate17createDefaultAxisEN2Qt11OrientationE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate9setDomainEP14AbstractDomain")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate12setPresenterEP14ChartPresenter")) {
      taken[9] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QAbstractSeriesPrivate::initializeDomain()
  void initializeDomain() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesPrivateCall0 cuteCall = reinterpret_cast<CuteQAbstractSeriesPrivateCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QAbstractSeriesPrivate::initializeAxes()
  void initializeAxes() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesPrivateCall1 cuteCall = reinterpret_cast<CuteQAbstractSeriesPrivateCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QAbstractSeriesPrivate::initializeTheme(int index, ChartTheme
  //      *theme, bool forced)
  void initializeTheme(int index, ChartTheme *theme, bool forced) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesPrivateCall2 cuteCall = reinterpret_cast<CuteQAbstractSeriesPrivateCall2>(taken[2]);
      cuteCall(this, index, theme, forced, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QAbstractSeriesPrivate::initializeGraphics(QGraphicsItem
  //      *parent)
  void initializeGraphics(QGraphicsItem *parent) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesPrivateCall3 cuteCall = reinterpret_cast<CuteQAbstractSeriesPrivateCall3>(taken[3]);
      cuteCall(this, parent, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void
  //      QAbstractSeriesPrivate::initializeAnimations(QChart::AnimationOpt
  //      ions options, int duration, QEasingCurve &curve)
  void initializeAnimations(
      QChart::AnimationOptions options,
      int duration,
      QEasingCurve &curve) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesPrivateCall4 cuteCall = reinterpret_cast<CuteQAbstractSeriesPrivateCall4>(taken[4]);
      cuteCall(this, static_cast<int>(options.toInt()), duration, &curve, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QList<QLegendMarker *>
  //      QAbstractSeriesPrivate::createLegendMarkers(QLegend *legend)
  QList<QLegendMarker *> createLegendMarkers(QLegend *legend) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesPrivateCall5 cuteCall = reinterpret_cast<CuteQAbstractSeriesPrivateCall5>(taken[5]);
      const QList<QLegendMarker *> * cuteGiven = cuteCall(this, legend, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return {};
  }

  //  QAbstractAxis::AxisType
  //      QAbstractSeriesPrivate::defaultAxisType(Qt::Orientation a0) const
  QAbstractAxis::AxisType defaultAxisType(
      Qt::Orientation a0) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesPrivateCall6 cuteCall = reinterpret_cast<CuteQAbstractSeriesPrivateCall6>(taken[6]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractAxis::AxisType>(cuteGiven);
    }
    return QAbstractAxis::AxisType();
  }

  //  QAbstractAxis
  //      *QAbstractSeriesPrivate::createDefaultAxis(Qt::Orientation a0)
  //      const
  QAbstractAxis *createDefaultAxis(Qt::Orientation a0) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesPrivateCall7 cuteCall = reinterpret_cast<CuteQAbstractSeriesPrivateCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractAxis *>(cuteGiven);
    }
    return nullptr;
  }

  //  void QAbstractSeriesPrivate::setDomain(AbstractDomain *domain)
  void setDomain(AbstractDomain *domain) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesPrivateCall8 cuteCall = reinterpret_cast<CuteQAbstractSeriesPrivateCall8>(taken[8]);
      cuteCall(this, domain, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSeriesPrivate::setDomain(domain);
  }

  //  void QAbstractSeriesPrivate::setPresenter(ChartPresenter *presenter)
  void setPresenter(ChartPresenter *presenter) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesPrivateCall9 cuteCall = reinterpret_cast<CuteQAbstractSeriesPrivateCall9>(taken[9]);
      cuteCall(this, presenter, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSeriesPrivate::setPresenter(presenter);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesPrivateCall10 cuteCall = reinterpret_cast<CuteQAbstractSeriesPrivateCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesPrivateCall11 cuteCall = reinterpret_cast<CuteQAbstractSeriesPrivateCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesPrivateCall12 cuteCall = reinterpret_cast<CuteQAbstractSeriesPrivateCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesPrivateCall13 cuteCall = reinterpret_cast<CuteQAbstractSeriesPrivateCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesPrivateCall14 cuteCall = reinterpret_cast<CuteQAbstractSeriesPrivateCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesPrivateCall15 cuteCall = reinterpret_cast<CuteQAbstractSeriesPrivateCall15>(taken[15]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesPrivateCall16 cuteCall = reinterpret_cast<CuteQAbstractSeriesPrivateCall16>(taken[16]);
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
    return cuteClassMeta ? cuteClassMeta : QAbstractSeriesPrivate::metaObject();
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
    return QAbstractSeriesPrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAbstractSeriesPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QAbstractSeriesPrivate10metaObjectEv(
    const QAbstractSeriesPrivate *self) {
  return self->metaObject();
}

//  void *QAbstractSeriesPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QAbstractSeriesPrivate11qt_metacastEPKc(
    QAbstractSeriesPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAbstractSeriesPrivate::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QAbstractSeriesPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QAbstractSeriesPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAbstractSeriesPrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN22QAbstractSeriesPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAbstractSeriesPrivate::tr(s, c, n));
}

//  QAbstractSeriesPrivate::~QAbstractSeriesPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QAbstractSeriesPrivateD1Ev(QAbstractSeriesPrivate *self) {
  delete self;
}

//  void QAbstractSeriesPrivate::initializeDomain()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QAbstractSeriesPrivate16initializeDomainEv(
    QAbstractSeriesPrivate *self) {
  self->initializeDomain();
}

//  void QAbstractSeriesPrivate::initializeAxes()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QAbstractSeriesPrivate14initializeAxesEv(
    QAbstractSeriesPrivate *self) {
  self->initializeAxes();
}

//  void QAbstractSeriesPrivate::initializeTheme(int index, ChartTheme
//      *theme, bool forced)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QAbstractSeriesPrivate15initializeThemeEiP10ChartThemeb(
    QAbstractSeriesPrivate *self,
    int index,
    ChartTheme *theme,
    bool forced) {
  self->initializeTheme(index, theme, forced);
}

//  void QAbstractSeriesPrivate::initializeGraphics(QGraphicsItem *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QAbstractSeriesPrivate18initializeGraphicsEP13QGraphicsItem(
    QAbstractSeriesPrivate *self,
    QGraphicsItem *parent) {
  self->initializeGraphics(parent);
}

//  void
//      QAbstractSeriesPrivate::initializeAnimations(QChart::AnimationOptions
//      options, int duration, QEasingCurve &curve)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QAbstractSeriesPrivate20initializeAnimationsE6QFlagsIN6QChart15AnimationOptionEEiR12QEasingCurve(
    QAbstractSeriesPrivate *self,
    int options,
    int duration,
    QEasingCurve *curve) {
  self->initializeAnimations(
      QFlags<QChart::AnimationOption>::fromInt(options),
      duration,
      *curve);
}

//  QList<QLegendMarker *>
//      QAbstractSeriesPrivate::createLegendMarkers(QLegend *legend)
extern "C" Q_DECL_EXPORT
QList<QLegendMarker *> *ritual_ZN22QAbstractSeriesPrivate19createLegendMarkersEP7QLegend(
    QAbstractSeriesPrivate *self,
    QLegend *legend) {
  return new QList<QLegendMarker *>(self->createLegendMarkers(legend));
}

//  QAbstractAxis::AxisType
//      QAbstractSeriesPrivate::defaultAxisType(Qt::Orientation a0) const
extern "C" Q_DECL_EXPORT
QAbstractAxis::AxisType ritual_ZNK22QAbstractSeriesPrivate15defaultAxisTypeEN2Qt11OrientationE(
    const QAbstractSeriesPrivate *self,
    Qt::Orientation a0) {
  return self->defaultAxisType(a0);
}

//  QAbstractAxis *QAbstractSeriesPrivate::createDefaultAxis(Qt::Orientation
//      a0) const
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_ZNK22QAbstractSeriesPrivate17createDefaultAxisEN2Qt11OrientationE(
    const QAbstractSeriesPrivate *self,
    Qt::Orientation a0) {
  return self->createDefaultAxis(a0);
}

//  ChartItem *QAbstractSeriesPrivate::chartItem()
extern "C" Q_DECL_EXPORT
ChartItem *ritual_ZN22QAbstractSeriesPrivate9chartItemEv(
    QAbstractSeriesPrivate *self) {
  return self->chartItem();
}

//  void QAbstractSeriesPrivate::setDomain(AbstractDomain *domain)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QAbstractSeriesPrivate9setDomainEP14AbstractDomain(
    QAbstractSeriesPrivate *self,
    AbstractDomain *domain) {
  self->setDomain(domain);
}

//  AbstractDomain *QAbstractSeriesPrivate::domain()
extern "C" Q_DECL_EXPORT
AbstractDomain *ritual_ZN22QAbstractSeriesPrivate6domainEv(
    QAbstractSeriesPrivate *self) {
  return self->domain();
}

//  void QAbstractSeriesPrivate::setPresenter(ChartPresenter *presenter)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QAbstractSeriesPrivate12setPresenterEP14ChartPresenter(
    QAbstractSeriesPrivate *self,
    ChartPresenter *presenter) {
  self->setPresenter(presenter);
}

//  ChartPresenter *QAbstractSeriesPrivate::presenter() const
extern "C" Q_DECL_EXPORT
ChartPresenter *ritual_ZNK22QAbstractSeriesPrivate9presenterEv(
    const QAbstractSeriesPrivate *self) {
  return self->presenter();
}

//  QChart *QAbstractSeriesPrivate::chart()
extern "C" Q_DECL_EXPORT
QChart *ritual_ZN22QAbstractSeriesPrivate5chartEv(
    QAbstractSeriesPrivate *self) {
  return self->chart();
}

//  void QAbstractSeriesPrivate::setBlockOpenGL(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QAbstractSeriesPrivate14setBlockOpenGLEb(
    QAbstractSeriesPrivate *self,
    bool enable) {
  self->setBlockOpenGL(enable);
}

//  void QAbstractSeriesPrivate::countChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QAbstractSeriesPrivate12countChangedEv(
    QAbstractSeriesPrivate *self) {
  self->countChanged();
}

//  a Python function taken by a CuteQAbstractSeriesPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractSeriesPrivate(
    QAbstractSeriesPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractSeriesPrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QAbstractSeriesPrivate, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractSeriesPrivate() {
  return &QAbstractSeriesPrivate::staticMetaObject;
}

//  void QAbstractSeriesPrivate::setDomain(AbstractDomain *domain)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QAbstractSeriesPrivate9setDomainEP14AbstractDomain(
    QAbstractSeriesPrivate *self,
    AbstractDomain *domain) {
  self->QAbstractSeriesPrivate::setDomain(domain);
}

//  void QAbstractSeriesPrivate::setPresenter(ChartPresenter *presenter)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QAbstractSeriesPrivate12setPresenterEP14ChartPresenter(
    QAbstractSeriesPrivate *self,
    ChartPresenter *presenter) {
  self->QAbstractSeriesPrivate::setPresenter(presenter);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCharts/qabstractaxis.h>

//  reads the data member QAbstractSeries * QAbstractSeriesPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QAbstractSeries *ritual_get_22QAbstractSeriesPrivate5q_ptr(
    QAbstractSeriesPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QAbstractSeries * QAbstractSeriesPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_22QAbstractSeriesPrivate5q_ptr(
    QAbstractSeriesPrivate *self,
    QAbstractSeries *value) {
  self->q_ptr = value;
}

//  reads the data member QChart * QAbstractSeriesPrivate::m_chart
extern "C" Q_DECL_EXPORT
QChart *ritual_get_22QAbstractSeriesPrivate7m_chart(
    QAbstractSeriesPrivate *self) {
  return self->m_chart;
}

//  writes the data member QChart * QAbstractSeriesPrivate::m_chart
extern "C" Q_DECL_EXPORT
void ritual_set_22QAbstractSeriesPrivate7m_chart(
    QAbstractSeriesPrivate *self,
    QChart *value) {
  self->m_chart = value;
}

//  reads the data member QList<QAbstractAxis *>
//      QAbstractSeriesPrivate::m_axes
extern "C" Q_DECL_EXPORT
QList<QAbstractAxis *> *ritual_get_22QAbstractSeriesPrivate6m_axes(
    QAbstractSeriesPrivate *self) {
  return &self->m_axes;
}

//  writes the data member QList<QAbstractAxis *>
//      QAbstractSeriesPrivate::m_axes
extern "C" Q_DECL_EXPORT
void ritual_set_22QAbstractSeriesPrivate6m_axes(
    QAbstractSeriesPrivate *self,
    const QList<QAbstractAxis *> *value) {
  self->m_axes = *value;
}

//  reads the data member QString QAbstractSeriesPrivate::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QAbstractSeriesPrivate6m_name(
    QAbstractSeriesPrivate *self) {
  return new QString(self->m_name);
}

//  writes the data member QString QAbstractSeriesPrivate::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_22QAbstractSeriesPrivate6m_name(
    QAbstractSeriesPrivate *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member bool QAbstractSeriesPrivate::m_visible
extern "C" Q_DECL_EXPORT
bool ritual_get_22QAbstractSeriesPrivate9m_visible(
    QAbstractSeriesPrivate *self) {
  return self->m_visible;
}

//  writes the data member bool QAbstractSeriesPrivate::m_visible
extern "C" Q_DECL_EXPORT
void ritual_set_22QAbstractSeriesPrivate9m_visible(
    QAbstractSeriesPrivate *self,
    bool value) {
  self->m_visible = value;
}

//  reads the data member qreal QAbstractSeriesPrivate::m_opacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QAbstractSeriesPrivate9m_opacity(
    QAbstractSeriesPrivate *self) {
  return self->m_opacity;
}

//  writes the data member qreal QAbstractSeriesPrivate::m_opacity
extern "C" Q_DECL_EXPORT
void ritual_set_22QAbstractSeriesPrivate9m_opacity(
    QAbstractSeriesPrivate *self,
    qreal value) {
  self->m_opacity = value;
}

//  reads the data member ChartPresenter *
//      QAbstractSeriesPrivate::m_presenter
extern "C" Q_DECL_EXPORT
ChartPresenter *ritual_get_22QAbstractSeriesPrivate11m_presenter(
    QAbstractSeriesPrivate *self) {
  return self->m_presenter;
}

//  writes the data member ChartPresenter *
//      QAbstractSeriesPrivate::m_presenter
extern "C" Q_DECL_EXPORT
void ritual_set_22QAbstractSeriesPrivate11m_presenter(
    QAbstractSeriesPrivate *self,
    ChartPresenter *value) {
  self->m_presenter = value;
}

//  reads the data member bool QAbstractSeriesPrivate::m_useOpenGL
extern "C" Q_DECL_EXPORT
bool ritual_get_22QAbstractSeriesPrivate11m_useOpenGL(
    QAbstractSeriesPrivate *self) {
  return self->m_useOpenGL;
}

//  writes the data member bool QAbstractSeriesPrivate::m_useOpenGL
extern "C" Q_DECL_EXPORT
void ritual_set_22QAbstractSeriesPrivate11m_useOpenGL(
    QAbstractSeriesPrivate *self,
    bool value) {
  self->m_useOpenGL = value;
}

//  reads the data member bool QAbstractSeriesPrivate::m_blockOpenGL
extern "C" Q_DECL_EXPORT
bool ritual_get_22QAbstractSeriesPrivate13m_blockOpenGL(
    QAbstractSeriesPrivate *self) {
  return self->m_blockOpenGL;
}

//  writes the data member bool QAbstractSeriesPrivate::m_blockOpenGL
extern "C" Q_DECL_EXPORT
void ritual_set_22QAbstractSeriesPrivate13m_blockOpenGL(
    QAbstractSeriesPrivate *self,
    bool value) {
  self->m_blockOpenGL = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QAbstractSeriesPrivate::QAbstractSeriesPrivate(QAbstractSeries *q)
extern "C" Q_DECL_EXPORT
QAbstractSeriesPrivate *ritual_ZN22QAbstractSeriesPrivateC1EP15QAbstractSeries(
    QAbstractSeries *q) {
  return new CuteQAbstractSeriesPrivate(q);
}
