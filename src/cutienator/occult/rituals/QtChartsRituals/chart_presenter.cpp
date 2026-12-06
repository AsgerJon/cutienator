//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/chartpresenter_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/chartpresenter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/chartaxiselement_p.h>
#include <QtCharts/6.12.0/QtCharts/private/chartitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qbrush.h>
#include <QtGui/qpen.h>
#include <QtGui/qfont.h>
#include <QtCore/qlocale.h>
#if QT_CONFIG(easingcurve)
#include <QtCore/qeasingcurve.h>
#endif
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A ChartPresenter that Python can take functions over in. Every ChartPresenter
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteChartPresenterCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteChartPresenterCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteChartPresenterCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteChartPresenterCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteChartPresenterCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteChartPresenterCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteChartPresenterCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteChartPresenter : public ChartPresenter {
public:
  using ChartPresenter::ChartPresenter;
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
      CuteChartPresenterCall0 call = reinterpret_cast<CuteChartPresenterCall0>(taken[0]);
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
      CuteChartPresenterCall1 call = reinterpret_cast<CuteChartPresenterCall1>(taken[1]);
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
      CuteChartPresenterCall2 call = reinterpret_cast<CuteChartPresenterCall2>(taken[2]);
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
      CuteChartPresenterCall3 call = reinterpret_cast<CuteChartPresenterCall3>(taken[3]);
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
      CuteChartPresenterCall4 call = reinterpret_cast<CuteChartPresenterCall4>(taken[4]);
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
      CuteChartPresenterCall5 call = reinterpret_cast<CuteChartPresenterCall5>(taken[5]);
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
      CuteChartPresenterCall6 call = reinterpret_cast<CuteChartPresenterCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : ChartPresenter::metaObject();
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
    return ChartPresenter::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *ChartPresenter::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14ChartPresenter10metaObjectEv(
    const ChartPresenter *self) {
  return self->metaObject();
}

//  void *ChartPresenter::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14ChartPresenter11qt_metacastEPKc(
    ChartPresenter *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int ChartPresenter::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14ChartPresenter11qt_metacallEN11QMetaObject4CallEiPPv(
    ChartPresenter *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString ChartPresenter::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14ChartPresenter2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(ChartPresenter::tr(s, c, n));
}

//  ChartPresenter::ChartPresenter(QChart *chart, QChart::ChartType type)
extern "C" Q_DECL_EXPORT
ChartPresenter *ritual_ZN14ChartPresenterC1EP6QChartNS0_9ChartTypeE(
    QChart *chart,
    QChart::ChartType type) {
  return new CuteChartPresenter(chart, type);
}

//  ChartPresenter::~ChartPresenter()
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenterD1Ev(ChartPresenter *self) {
  delete self;
}

//  bool ChartPresenter::isFixedGeometry() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14ChartPresenter15isFixedGeometryEv(
    const ChartPresenter *self) {
  return self->isFixedGeometry();
}

//  void ChartPresenter::setFixedGeometry(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter16setFixedGeometryERK6QRectF(
    ChartPresenter *self,
    const QRectF *rect) {
  self->setFixedGeometry(*rect);
}

//  void ChartPresenter::setGeometry(QRectF rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter11setGeometryE6QRectF(
    ChartPresenter *self,
    const QRectF *rect) {
  self->setGeometry(*rect);
}

//  QRectF ChartPresenter::geometry() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK14ChartPresenter8geometryEv(const ChartPresenter *self) {
  return new QRectF(self->geometry());
}

//  void ChartPresenter::updateGeometry(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter14updateGeometryERK6QRectF(
    ChartPresenter *self,
    const QRectF *rect) {
  self->updateGeometry(*rect);
}

//  QGraphicsItem *ChartPresenter::rootItem()
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_ZN14ChartPresenter8rootItemEv(ChartPresenter *self) {
  return self->rootItem();
}

//  ChartBackground *ChartPresenter::backgroundElement()
extern "C" Q_DECL_EXPORT
ChartBackground *ritual_ZN14ChartPresenter17backgroundElementEv(
    ChartPresenter *self) {
  return self->backgroundElement();
}

//  QAbstractGraphicsShapeItem *ChartPresenter::plotAreaElement()
extern "C" Q_DECL_EXPORT
QAbstractGraphicsShapeItem *ritual_ZN14ChartPresenter15plotAreaElementEv(
    ChartPresenter *self) {
  return self->plotAreaElement();
}

//  ChartTitle *ChartPresenter::titleElement()
extern "C" Q_DECL_EXPORT
ChartTitle *ritual_ZN14ChartPresenter12titleElementEv(ChartPresenter *self) {
  return self->titleElement();
}

//  QList<ChartAxisElement *> ChartPresenter::axisItems() const
extern "C" Q_DECL_EXPORT
QList<ChartAxisElement *> *ritual_ZNK14ChartPresenter9axisItemsEv(
    const ChartPresenter *self) {
  return new QList<ChartAxisElement *>(self->axisItems());
}

//  QList<ChartItem *> ChartPresenter::chartItems() const
extern "C" Q_DECL_EXPORT
QList<ChartItem *> *ritual_ZNK14ChartPresenter10chartItemsEv(
    const ChartPresenter *self) {
  return new QList<ChartItem *>(self->chartItems());
}

//  QLegend *ChartPresenter::legend()
extern "C" Q_DECL_EXPORT
QLegend *ritual_ZN14ChartPresenter6legendEv(ChartPresenter *self) {
  return self->legend();
}

//  void ChartPresenter::setBackgroundBrush(const QBrush &brush)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter18setBackgroundBrushERK6QBrush(
    ChartPresenter *self,
    const QBrush *brush) {
  self->setBackgroundBrush(*brush);
}

//  QBrush ChartPresenter::backgroundBrush() const
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZNK14ChartPresenter15backgroundBrushEv(
    const ChartPresenter *self) {
  return new QBrush(self->backgroundBrush());
}

//  void ChartPresenter::setBackgroundPen(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter16setBackgroundPenERK4QPen(
    ChartPresenter *self,
    const QPen *pen) {
  self->setBackgroundPen(*pen);
}

//  QPen ChartPresenter::backgroundPen() const
extern "C" Q_DECL_EXPORT
QPen *ritual_ZNK14ChartPresenter13backgroundPenEv(
    const ChartPresenter *self) {
  return new QPen(self->backgroundPen());
}

//  void ChartPresenter::setBackgroundRoundness(qreal diameter)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter22setBackgroundRoundnessEd(
    ChartPresenter *self,
    qreal diameter) {
  self->setBackgroundRoundness(diameter);
}

//  qreal ChartPresenter::backgroundRoundness() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14ChartPresenter19backgroundRoundnessEv(
    const ChartPresenter *self) {
  return self->backgroundRoundness();
}

//  void ChartPresenter::setPlotAreaBackgroundBrush(const QBrush &brush)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter26setPlotAreaBackgroundBrushERK6QBrush(
    ChartPresenter *self,
    const QBrush *brush) {
  self->setPlotAreaBackgroundBrush(*brush);
}

//  QBrush ChartPresenter::plotAreaBackgroundBrush() const
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZNK14ChartPresenter23plotAreaBackgroundBrushEv(
    const ChartPresenter *self) {
  return new QBrush(self->plotAreaBackgroundBrush());
}

//  void ChartPresenter::setPlotAreaBackgroundPen(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter24setPlotAreaBackgroundPenERK4QPen(
    ChartPresenter *self,
    const QPen *pen) {
  self->setPlotAreaBackgroundPen(*pen);
}

//  QPen ChartPresenter::plotAreaBackgroundPen() const
extern "C" Q_DECL_EXPORT
QPen *ritual_ZNK14ChartPresenter21plotAreaBackgroundPenEv(
    const ChartPresenter *self) {
  return new QPen(self->plotAreaBackgroundPen());
}

//  void ChartPresenter::setTitle(const QString &title)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter8setTitleERK7QString(
    ChartPresenter *self,
    const QString *title) {
  self->setTitle(*title);
}

//  QString ChartPresenter::title() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14ChartPresenter5titleEv(const ChartPresenter *self) {
  return new QString(self->title());
}

//  void ChartPresenter::setTitleFont(const QFont &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter12setTitleFontERK5QFont(
    ChartPresenter *self,
    const QFont *font) {
  self->setTitleFont(*font);
}

//  QFont ChartPresenter::titleFont() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK14ChartPresenter9titleFontEv(const ChartPresenter *self) {
  return new QFont(self->titleFont());
}

//  void ChartPresenter::setTitleBrush(const QBrush &brush)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter13setTitleBrushERK6QBrush(
    ChartPresenter *self,
    const QBrush *brush) {
  self->setTitleBrush(*brush);
}

//  QBrush ChartPresenter::titleBrush() const
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZNK14ChartPresenter10titleBrushEv(
    const ChartPresenter *self) {
  return new QBrush(self->titleBrush());
}

//  void ChartPresenter::setBackgroundVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter20setBackgroundVisibleEb(
    ChartPresenter *self,
    bool visible) {
  self->setBackgroundVisible(visible);
}

//  bool ChartPresenter::isBackgroundVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14ChartPresenter19isBackgroundVisibleEv(
    const ChartPresenter *self) {
  return self->isBackgroundVisible();
}

//  void ChartPresenter::setPlotAreaBackgroundVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter28setPlotAreaBackgroundVisibleEb(
    ChartPresenter *self,
    bool visible) {
  self->setPlotAreaBackgroundVisible(visible);
}

//  bool ChartPresenter::isPlotAreaBackgroundVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14ChartPresenter27isPlotAreaBackgroundVisibleEv(
    const ChartPresenter *self) {
  return self->isPlotAreaBackgroundVisible();
}

//  void ChartPresenter::setBackgroundDropShadowEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter30setBackgroundDropShadowEnabledEb(
    ChartPresenter *self,
    bool enabled) {
  self->setBackgroundDropShadowEnabled(enabled);
}

//  bool ChartPresenter::isBackgroundDropShadowEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14ChartPresenter29isBackgroundDropShadowEnabledEv(
    const ChartPresenter *self) {
  return self->isBackgroundDropShadowEnabled();
}

//  void ChartPresenter::setLocalizeNumbers(bool localize)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter18setLocalizeNumbersEb(
    ChartPresenter *self,
    bool localize) {
  self->setLocalizeNumbers(localize);
}

//  bool ChartPresenter::localizeNumbers() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14ChartPresenter15localizeNumbersEv(
    const ChartPresenter *self) {
  return self->localizeNumbers();
}

//  void ChartPresenter::setLocale(const QLocale &locale)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter9setLocaleERK7QLocale(
    ChartPresenter *self,
    const QLocale *locale) {
  self->setLocale(*locale);
}

//  const QLocale &ChartPresenter::locale() const
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZNK14ChartPresenter6localeEv(const ChartPresenter *self) {
  return new QLocale(self->locale());
}

//  void ChartPresenter::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter10setVisibleEb(
    ChartPresenter *self,
    bool visible) {
  self->setVisible(visible);
}

//  void ChartPresenter::setAnimationOptions(QChart::AnimationOptions
//      options)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter19setAnimationOptionsE6QFlagsIN6QChart15AnimationOptionEE(
    ChartPresenter *self,
    int options) {
  self->setAnimationOptions(
      QFlags<QChart::AnimationOption>::fromInt(options));
}

//  QChart::AnimationOptions ChartPresenter::animationOptions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14ChartPresenter16animationOptionsEv(
    const ChartPresenter *self) {
  return static_cast<int>(self->animationOptions().toInt());
}

//  void ChartPresenter::setAnimationDuration(int msecs)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter20setAnimationDurationEi(
    ChartPresenter *self,
    int msecs) {
  self->setAnimationDuration(msecs);
}

//  int ChartPresenter::animationDuration() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14ChartPresenter17animationDurationEv(
    const ChartPresenter *self) {
  return self->animationDuration();
}

//  void ChartPresenter::setAnimationEasingCurve(const QEasingCurve &curve)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter23setAnimationEasingCurveERK12QEasingCurve(
    ChartPresenter *self,
    const QEasingCurve *curve) {
  self->setAnimationEasingCurve(*curve);
}

//  QEasingCurve ChartPresenter::animationEasingCurve() const
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_ZNK14ChartPresenter20animationEasingCurveEv(
    const ChartPresenter *self) {
  return new QEasingCurve(self->animationEasingCurve());
}

//  void ChartPresenter::startAnimation(ChartAnimation *animation)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter14startAnimationEP14ChartAnimation(
    ChartPresenter *self,
    ChartAnimation *animation) {
  self->startAnimation(animation);
}

//  void ChartPresenter::setState(State state, QPointF point)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter8setStateENS_5StateE7QPointF(
    ChartPresenter *self,
    ChartPresenter::State state,
    const QPointF *point) {
  self->setState(state, *point);
}

//  State ChartPresenter::state() const
extern "C" Q_DECL_EXPORT
ChartPresenter::State ritual_ZNK14ChartPresenter5stateEv(
    const ChartPresenter *self) {
  return self->state();
}

//  QPointF ChartPresenter::statePoint() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK14ChartPresenter10statePointEv(
    const ChartPresenter *self) {
  return new QPointF(self->statePoint());
}

//  AbstractChartLayout *ChartPresenter::layout()
extern "C" Q_DECL_EXPORT
AbstractChartLayout *ritual_ZN14ChartPresenter6layoutEv(
    ChartPresenter *self) {
  return self->layout();
}

//  QChart::ChartType ChartPresenter::chartType() const
extern "C" Q_DECL_EXPORT
QChart::ChartType ritual_ZNK14ChartPresenter9chartTypeEv(
    const ChartPresenter *self) {
  return self->chartType();
}

//  QChart *ChartPresenter::chart()
extern "C" Q_DECL_EXPORT
QChart *ritual_ZN14ChartPresenter5chartEv(ChartPresenter *self) {
  return self->chart();
}

//  QRectF ChartPresenter::textBoundingRect(const QFont &font, const QString
//      &text, qreal angle)
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZN14ChartPresenter16textBoundingRectERK5QFontRK7QStringd(
    const QFont *font,
    const QString *text,
    qreal angle) {
  return new QRectF(ChartPresenter::textBoundingRect(*font, *text, angle));
}

//  QString ChartPresenter::truncatedText(const QFont &font, const QString
//      &text, qreal angle, qreal maxWidth, qreal maxHeight, QRectF
//      &boundingRect)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14ChartPresenter13truncatedTextERK5QFontRK7QStringdddR6QRectF(
    const QFont *font,
    const QString *text,
    qreal angle,
    qreal maxWidth,
    qreal maxHeight,
    QRectF *boundingRect) {
  return new QString(
      ChartPresenter::truncatedText(
          *font,
          *text,
          angle,
          maxWidth,
          maxHeight,
          *boundingRect));
}

//  qreal ChartPresenter::textMargin()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN14ChartPresenter10textMarginEv() {
  return ChartPresenter::textMargin();
}

//  QString ChartPresenter::numberToString(double value, char f, int prec)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14ChartPresenter14numberToStringEdci(
    ChartPresenter *self,
    double value,
    char f,
    int prec) {
  return new QString(self->numberToString(value, f, prec));
}

//  QString ChartPresenter::numberToString(int value)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14ChartPresenter14numberToStringEi(
    ChartPresenter *self,
    int value) {
  return new QString(self->numberToString(value));
}

//  void ChartPresenter::updateGLWidget()
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter14updateGLWidgetEv(ChartPresenter *self) {
  self->updateGLWidget();
}

//  void ChartPresenter::glSetUseWidget(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter14glSetUseWidgetEb(
    ChartPresenter *self,
    bool enable) {
  self->glSetUseWidget(enable);
}

//  void ChartPresenter::createBackgroundItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter20createBackgroundItemEv(
    ChartPresenter *self) {
  self->createBackgroundItem();
}

//  void ChartPresenter::createPlotAreaBackgroundItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter28createPlotAreaBackgroundItemEv(
    ChartPresenter *self) {
  self->createPlotAreaBackgroundItem();
}

//  void ChartPresenter::createTitleItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter15createTitleItemEv(ChartPresenter *self) {
  self->createTitleItem();
}

//  void ChartPresenter::handleSeriesAdded(QAbstractSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter17handleSeriesAddedEP15QAbstractSeries(
    ChartPresenter *self,
    QAbstractSeries *series) {
  self->handleSeriesAdded(series);
}

//  void ChartPresenter::handleSeriesRemoved(QAbstractSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter19handleSeriesRemovedEP15QAbstractSeries(
    ChartPresenter *self,
    QAbstractSeries *series) {
  self->handleSeriesRemoved(series);
}

//  void ChartPresenter::handleAxisAdded(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter15handleAxisAddedEP13QAbstractAxis(
    ChartPresenter *self,
    QAbstractAxis *axis) {
  self->handleAxisAdded(axis);
}

//  void ChartPresenter::handleAxisRemoved(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter17handleAxisRemovedEP13QAbstractAxis(
    ChartPresenter *self,
    QAbstractAxis *axis) {
  self->handleAxisRemoved(axis);
}

//  void ChartPresenter::plotAreaChanged(const QRectF &plotArea)
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartPresenter15plotAreaChangedERK6QRectF(
    ChartPresenter *self,
    const QRectF *plotArea) {
  self->plotAreaChanged(*plotArea);
}

//  a Python function taken by a CuteChartPresenter, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_ChartPresenter(
    ChartPresenter *self,
    const char *key,
    void *call) {
  return static_cast<CuteChartPresenter *>(self)->take(key, call);
}

//  the method list moc wrote for ChartPresenter, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_ChartPresenter() {
  return &ChartPresenter::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCharts/qabstractseries.h>
#include <QtCharts/qabstractaxis.h>

//  reads the data member QChart * ChartPresenter::m_chart
extern "C" Q_DECL_EXPORT
QChart *ritual_get_14ChartPresenter7m_chart(ChartPresenter *self) {
  return self->m_chart;
}

//  writes the data member QChart * ChartPresenter::m_chart
extern "C" Q_DECL_EXPORT
void ritual_set_14ChartPresenter7m_chart(
    ChartPresenter *self,
    QChart *value) {
  self->m_chart = value;
}

//  reads the data member QList<ChartItem *> ChartPresenter::m_chartItems
extern "C" Q_DECL_EXPORT
QList<ChartItem *> *ritual_get_14ChartPresenter12m_chartItems(
    ChartPresenter *self) {
  return &self->m_chartItems;
}

//  writes the data member QList<ChartItem *> ChartPresenter::m_chartItems
extern "C" Q_DECL_EXPORT
void ritual_set_14ChartPresenter12m_chartItems(
    ChartPresenter *self,
    const QList<ChartItem *> *value) {
  self->m_chartItems = *value;
}

//  reads the data member QList<ChartAxisElement *>
//      ChartPresenter::m_axisItems
extern "C" Q_DECL_EXPORT
QList<ChartAxisElement *> *ritual_get_14ChartPresenter11m_axisItems(
    ChartPresenter *self) {
  return &self->m_axisItems;
}

//  writes the data member QList<ChartAxisElement *>
//      ChartPresenter::m_axisItems
extern "C" Q_DECL_EXPORT
void ritual_set_14ChartPresenter11m_axisItems(
    ChartPresenter *self,
    const QList<ChartAxisElement *> *value) {
  self->m_axisItems = *value;
}

//  reads the data member QList<QAbstractSeries *> ChartPresenter::m_series
extern "C" Q_DECL_EXPORT
QList<QAbstractSeries *> *ritual_get_14ChartPresenter8m_series(
    ChartPresenter *self) {
  return &self->m_series;
}

//  writes the data member QList<QAbstractSeries *> ChartPresenter::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_14ChartPresenter8m_series(
    ChartPresenter *self,
    const QList<QAbstractSeries *> *value) {
  self->m_series = *value;
}

//  reads the data member QList<QAbstractAxis *> ChartPresenter::m_axes
extern "C" Q_DECL_EXPORT
QList<QAbstractAxis *> *ritual_get_14ChartPresenter6m_axes(
    ChartPresenter *self) {
  return &self->m_axes;
}

//  writes the data member QList<QAbstractAxis *> ChartPresenter::m_axes
extern "C" Q_DECL_EXPORT
void ritual_set_14ChartPresenter6m_axes(
    ChartPresenter *self,
    const QList<QAbstractAxis *> *value) {
  self->m_axes = *value;
}

//  reads the data member QChart::AnimationOptions ChartPresenter::m_options
extern "C" Q_DECL_EXPORT
int ritual_get_14ChartPresenter9m_options(ChartPresenter *self) {
  return static_cast<int>(self->m_options.toInt());
}

//  writes the data member QChart::AnimationOptions ChartPresenter::m_options
extern "C" Q_DECL_EXPORT
void ritual_set_14ChartPresenter9m_options(ChartPresenter *self, int value) {
  self->m_options = QFlags<QChart::AnimationOption>::fromInt(value);
}

//  reads the data member int ChartPresenter::m_animationDuration
extern "C" Q_DECL_EXPORT
int ritual_get_14ChartPresenter19m_animationDuration(ChartPresenter *self) {
  return self->m_animationDuration;
}

//  writes the data member int ChartPresenter::m_animationDuration
extern "C" Q_DECL_EXPORT
void ritual_set_14ChartPresenter19m_animationDuration(
    ChartPresenter *self,
    int value) {
  self->m_animationDuration = value;
}

//  reads the data member QEasingCurve ChartPresenter::m_animationCurve
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_get_14ChartPresenter16m_animationCurve(
    ChartPresenter *self) {
  return &self->m_animationCurve;
}

//  writes the data member QEasingCurve ChartPresenter::m_animationCurve
extern "C" Q_DECL_EXPORT
void ritual_set_14ChartPresenter16m_animationCurve(
    ChartPresenter *self,
    const QEasingCurve *value) {
  self->m_animationCurve = *value;
}

//  reads the data member State ChartPresenter::m_state
extern "C" Q_DECL_EXPORT
ChartPresenter::State ritual_get_14ChartPresenter7m_state(
    ChartPresenter *self) {
  return self->m_state;
}

//  writes the data member State ChartPresenter::m_state
extern "C" Q_DECL_EXPORT
void ritual_set_14ChartPresenter7m_state(
    ChartPresenter *self,
    ChartPresenter::State value) {
  self->m_state = value;
}

//  reads the data member QPointF ChartPresenter::m_statePoint
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_14ChartPresenter12m_statePoint(ChartPresenter *self) {
  return &self->m_statePoint;
}

//  writes the data member QPointF ChartPresenter::m_statePoint
extern "C" Q_DECL_EXPORT
void ritual_set_14ChartPresenter12m_statePoint(
    ChartPresenter *self,
    const QPointF *value) {
  self->m_statePoint = *value;
}

//  reads the data member AbstractChartLayout * ChartPresenter::m_layout
extern "C" Q_DECL_EXPORT
AbstractChartLayout *ritual_get_14ChartPresenter8m_layout(
    ChartPresenter *self) {
  return self->m_layout;
}

//  writes the data member AbstractChartLayout * ChartPresenter::m_layout
extern "C" Q_DECL_EXPORT
void ritual_set_14ChartPresenter8m_layout(
    ChartPresenter *self,
    AbstractChartLayout *value) {
  self->m_layout = value;
}

//  reads the data member ChartBackground * ChartPresenter::m_background
extern "C" Q_DECL_EXPORT
ChartBackground *ritual_get_14ChartPresenter12m_background(
    ChartPresenter *self) {
  return self->m_background;
}

//  writes the data member ChartBackground * ChartPresenter::m_background
extern "C" Q_DECL_EXPORT
void ritual_set_14ChartPresenter12m_background(
    ChartPresenter *self,
    ChartBackground *value) {
  self->m_background = value;
}

//  reads the data member QAbstractGraphicsShapeItem *
//      ChartPresenter::m_plotAreaBackground
extern "C" Q_DECL_EXPORT
QAbstractGraphicsShapeItem *ritual_get_14ChartPresenter20m_plotAreaBackground(
    ChartPresenter *self) {
  return self->m_plotAreaBackground;
}

//  writes the data member QAbstractGraphicsShapeItem *
//      ChartPresenter::m_plotAreaBackground
extern "C" Q_DECL_EXPORT
void ritual_set_14ChartPresenter20m_plotAreaBackground(
    ChartPresenter *self,
    QAbstractGraphicsShapeItem *value) {
  self->m_plotAreaBackground = value;
}

//  reads the data member ChartTitle * ChartPresenter::m_title
extern "C" Q_DECL_EXPORT
ChartTitle *ritual_get_14ChartPresenter7m_title(ChartPresenter *self) {
  return self->m_title;
}

//  writes the data member ChartTitle * ChartPresenter::m_title
extern "C" Q_DECL_EXPORT
void ritual_set_14ChartPresenter7m_title(
    ChartPresenter *self,
    ChartTitle *value) {
  self->m_title = value;
}

//  reads the data member QRectF ChartPresenter::m_rect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_14ChartPresenter6m_rect(ChartPresenter *self) {
  return &self->m_rect;
}

//  writes the data member QRectF ChartPresenter::m_rect
extern "C" Q_DECL_EXPORT
void ritual_set_14ChartPresenter6m_rect(
    ChartPresenter *self,
    const QRectF *value) {
  self->m_rect = *value;
}

//  reads the data member bool ChartPresenter::m_localizeNumbers
extern "C" Q_DECL_EXPORT
bool ritual_get_14ChartPresenter17m_localizeNumbers(ChartPresenter *self) {
  return self->m_localizeNumbers;
}

//  writes the data member bool ChartPresenter::m_localizeNumbers
extern "C" Q_DECL_EXPORT
void ritual_set_14ChartPresenter17m_localizeNumbers(
    ChartPresenter *self,
    bool value) {
  self->m_localizeNumbers = value;
}

//  reads the data member QLocale ChartPresenter::m_locale
extern "C" Q_DECL_EXPORT
QLocale *ritual_get_14ChartPresenter8m_locale(ChartPresenter *self) {
  return &self->m_locale;
}

//  writes the data member QLocale ChartPresenter::m_locale
extern "C" Q_DECL_EXPORT
void ritual_set_14ChartPresenter8m_locale(
    ChartPresenter *self,
    const QLocale *value) {
  self->m_locale = *value;
}

//  reads the data member bool ChartPresenter::m_glUseWidget
extern "C" Q_DECL_EXPORT
bool ritual_get_14ChartPresenter13m_glUseWidget(ChartPresenter *self) {
  return self->m_glUseWidget;
}

//  writes the data member bool ChartPresenter::m_glUseWidget
extern "C" Q_DECL_EXPORT
void ritual_set_14ChartPresenter13m_glUseWidget(
    ChartPresenter *self,
    bool value) {
  self->m_glUseWidget = value;
}

//  reads the data member QRectF ChartPresenter::m_fixedRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_14ChartPresenter11m_fixedRect(ChartPresenter *self) {
  return &self->m_fixedRect;
}

//  writes the data member QRectF ChartPresenter::m_fixedRect
extern "C" Q_DECL_EXPORT
void ritual_set_14ChartPresenter11m_fixedRect(
    ChartPresenter *self,
    const QRectF *value) {
  self->m_fixedRect = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_OPENGL)
//  reads the data member QPointer<GLWidget> ChartPresenter::m_glWidget
extern "C" Q_DECL_EXPORT
GLWidget *ritual_get_14ChartPresenter10m_glWidget(ChartPresenter *self) {
  return (self->m_glWidget).data();
}
#endif  // !defined(QT_NO_OPENGL)

#if !defined(QT_NO_OPENGL)
//  writes the data member QPointer<GLWidget> ChartPresenter::m_glWidget
extern "C" Q_DECL_EXPORT
void ritual_set_14ChartPresenter10m_glWidget(
    ChartPresenter *self,
    GLWidget *value) {
  self->m_glWidget = QPointer<GLWidget>(value);
}
#endif  // !defined(QT_NO_OPENGL)
