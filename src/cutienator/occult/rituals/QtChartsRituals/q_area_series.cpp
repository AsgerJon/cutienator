//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/qareaseries.h, Qt 6.12.0. Changes made here are lost, save
//  'cuteBeforeRemoval', 'cuteLineHears', 'QAreaSeries', 'setUpperSeries',
//  'setLowerSeries', written by hand on 2026-12-24, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtCharts/qchartglobal.h>
#if QT_CONFIG(charts_area_chart)
#include <QtCharts/qareaseries.h>
#include <QtCore/qstring.h>
#include <QtGui/qpen.h>
#include <QtGui/qbrush.h>
#include <QtGui/qcolor.h>
#include <QtGui/qfont.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QAreaSeries that Python can take functions over in. Every QAreaSeries
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQAreaSeriesCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAreaSeriesCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAreaSeriesCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAreaSeriesCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAreaSeriesCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAreaSeriesCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAreaSeriesCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAreaSeriesCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAreaSeries : public QAreaSeries {
public:
  using QAreaSeries::QAreaSeries;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK15QAbstractSeries4typeEv")) {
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

  //  QAbstractSeries::SeriesType QAreaSeries::type() const
  QAbstractSeries::SeriesType type() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAreaSeriesCall0 cuteCall = reinterpret_cast<CuteQAreaSeriesCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractSeries::SeriesType>(cuteGiven);
    }
    return QAreaSeries::type();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAreaSeriesCall1 cuteCall = reinterpret_cast<CuteQAreaSeriesCall1>(taken[1]);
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
      CuteQAreaSeriesCall2 cuteCall = reinterpret_cast<CuteQAreaSeriesCall2>(taken[2]);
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
      CuteQAreaSeriesCall3 cuteCall = reinterpret_cast<CuteQAreaSeriesCall3>(taken[3]);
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
      CuteQAreaSeriesCall4 cuteCall = reinterpret_cast<CuteQAreaSeriesCall4>(taken[4]);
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
      CuteQAreaSeriesCall5 cuteCall = reinterpret_cast<CuteQAreaSeriesCall5>(taken[5]);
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
      CuteQAreaSeriesCall6 cuteCall = reinterpret_cast<CuteQAreaSeriesCall6>(taken[6]);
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
      CuteQAreaSeriesCall7 cuteCall = reinterpret_cast<CuteQAreaSeriesCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QAreaSeries::metaObject();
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
    return QAreaSeries::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAreaSeries::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QAreaSeries10metaObjectEv(
    const QAreaSeries *self) {
  return self->metaObject();
}

//  void *QAreaSeries::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QAreaSeries11qt_metacastEPKc(
    QAreaSeries *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAreaSeries::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QAreaSeries11qt_metacallEN11QMetaObject4CallEiPPv(
    QAreaSeries *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAreaSeries::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QAreaSeries2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAreaSeries::tr(s, c, n));
}

//  QAreaSeries::QAreaSeries(QObject *parent)
extern "C" Q_DECL_EXPORT
QAreaSeries *ritual_ZN11QAreaSeriesC1EP7QObject(QObject *parent) {
  return new CuteQAreaSeries(parent);
}

//  By hand on 2026-12-24 (the ledger's P272): what draws an area keeps the
//  bare addresses of its two lines, and of those it had before, for as long
//  as it is in its chart. As a line goes the area is taken out of the chart,
//  and put into it again without that line: with none above it draws
//  nothing.
#include <QtCharts/qabstractaxis.h>
#include <QtCharts/qchart.h>
#include <QtCharts/qlineseries.h>
#include <functional>
#include <memory>
void cuteBeforeRemoval(
    QObject *object, QObject *user, std::function<bool()> call);

static void cuteLineHears(QAreaSeries *self, QLineSeries *line) {
  if (!line)
    return;
  const auto gone = std::make_shared<bool>(false);
  const auto call = [self, line, gone] {
    if (*gone)
      return false;
    *gone = true;
    QChart *chart = self->chart();
    const QList<QAbstractAxis *> axes = self->attachedAxes();
    if (chart)
      chart->removeSeries(self);
    if (self->upperSeries() == line)
      self->setUpperSeries(new QLineSeries(self));
    if (self->lowerSeries() == line)
      self->setLowerSeries(nullptr);
    if (chart) {
      chart->addSeries(self);
      for (QAbstractAxis *axis : axes)
        self->attachAxis(axis);
    }
    return false;
  };
  cuteBeforeRemoval(line, self, call);
  //  With its parent it goes at once.
  QObject::connect(line, &QObject::destroyed, self, call);
}

//  QAreaSeries::QAreaSeries(QLineSeries *upperSeries, QLineSeries
//      *lowerSeries)
extern "C" Q_DECL_EXPORT
QAreaSeries *ritual_ZN11QAreaSeriesC1EP11QLineSeriesS1_(
    QLineSeries *upperSeries,
    QLineSeries *lowerSeries) {
  //  Qt makes it a child of the line above. It is one of its chart, and
  //  holds the line instead; see the constructor of the cute class.
  auto *self = new CuteQAreaSeries(upperSeries, lowerSeries);
  self->setParent(nullptr);
  return self;
}

//  QAreaSeries::~QAreaSeries()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeriesD1Ev(QAreaSeries *self) {
  delete self;
}

//  QAbstractSeries::SeriesType QAreaSeries::type() const
extern "C" Q_DECL_EXPORT
QAbstractSeries::SeriesType ritual_ZNK11QAreaSeries4typeEv(
    const QAreaSeries *self) {
  return self->type();
}

//  void QAreaSeries::setUpperSeries(QLineSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries14setUpperSeriesEP11QLineSeries(
    QAreaSeries *self,
    QLineSeries *series) {
  self->setUpperSeries(series);
  cuteLineHears(self, series);
}

//  QLineSeries *QAreaSeries::upperSeries() const
extern "C" Q_DECL_EXPORT
QLineSeries *ritual_ZNK11QAreaSeries11upperSeriesEv(
    const QAreaSeries *self) {
  return self->upperSeries();
}

//  void QAreaSeries::setLowerSeries(QLineSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries14setLowerSeriesEP11QLineSeries(
    QAreaSeries *self,
    QLineSeries *series) {
  self->setLowerSeries(series);
  cuteLineHears(self, series);
}

//  QLineSeries *QAreaSeries::lowerSeries() const
extern "C" Q_DECL_EXPORT
QLineSeries *ritual_ZNK11QAreaSeries11lowerSeriesEv(
    const QAreaSeries *self) {
  return self->lowerSeries();
}

//  void QAreaSeries::setPen(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries6setPenERK4QPen(
    QAreaSeries *self,
    const QPen *pen) {
  self->setPen(*pen);
}

//  QPen QAreaSeries::pen() const
extern "C" Q_DECL_EXPORT
QPen *ritual_ZNK11QAreaSeries3penEv(const QAreaSeries *self) {
  return new QPen(self->pen());
}

//  void QAreaSeries::setBrush(const QBrush &brush)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries8setBrushERK6QBrush(
    QAreaSeries *self,
    const QBrush *brush) {
  self->setBrush(*brush);
}

//  QBrush QAreaSeries::brush() const
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZNK11QAreaSeries5brushEv(const QAreaSeries *self) {
  return new QBrush(self->brush());
}

//  void QAreaSeries::setColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries8setColorERK6QColor(
    QAreaSeries *self,
    const QColor *color) {
  self->setColor(*color);
}

//  QColor QAreaSeries::color() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK11QAreaSeries5colorEv(const QAreaSeries *self) {
  return new QColor(self->color());
}

//  void QAreaSeries::setBorderColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries14setBorderColorERK6QColor(
    QAreaSeries *self,
    const QColor *color) {
  self->setBorderColor(*color);
}

//  QColor QAreaSeries::borderColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK11QAreaSeries11borderColorEv(const QAreaSeries *self) {
  return new QColor(self->borderColor());
}

//  void QAreaSeries::setPointsVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries16setPointsVisibleEb(
    QAreaSeries *self,
    bool visible) {
  self->setPointsVisible(visible);
}

//  bool QAreaSeries::pointsVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QAreaSeries13pointsVisibleEv(const QAreaSeries *self) {
  return self->pointsVisible();
}

//  void QAreaSeries::setPointLabelsFormat(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries20setPointLabelsFormatERK7QString(
    QAreaSeries *self,
    const QString *format) {
  self->setPointLabelsFormat(*format);
}

//  QString QAreaSeries::pointLabelsFormat() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QAreaSeries17pointLabelsFormatEv(
    const QAreaSeries *self) {
  return new QString(self->pointLabelsFormat());
}

//  void QAreaSeries::setPointLabelsVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries21setPointLabelsVisibleEb(
    QAreaSeries *self,
    bool visible) {
  self->setPointLabelsVisible(visible);
}

//  bool QAreaSeries::pointLabelsVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QAreaSeries18pointLabelsVisibleEv(const QAreaSeries *self) {
  return self->pointLabelsVisible();
}

//  void QAreaSeries::setPointLabelsFont(const QFont &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries18setPointLabelsFontERK5QFont(
    QAreaSeries *self,
    const QFont *font) {
  self->setPointLabelsFont(*font);
}

//  QFont QAreaSeries::pointLabelsFont() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK11QAreaSeries15pointLabelsFontEv(const QAreaSeries *self) {
  return new QFont(self->pointLabelsFont());
}

//  void QAreaSeries::setPointLabelsColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries19setPointLabelsColorERK6QColor(
    QAreaSeries *self,
    const QColor *color) {
  self->setPointLabelsColor(*color);
}

//  QColor QAreaSeries::pointLabelsColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK11QAreaSeries16pointLabelsColorEv(
    const QAreaSeries *self) {
  return new QColor(self->pointLabelsColor());
}

//  void QAreaSeries::setPointLabelsClipping(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries22setPointLabelsClippingEb(
    QAreaSeries *self,
    bool enabled) {
  self->setPointLabelsClipping(enabled);
}

//  bool QAreaSeries::pointLabelsClipping() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QAreaSeries19pointLabelsClippingEv(
    const QAreaSeries *self) {
  return self->pointLabelsClipping();
}

//  void QAreaSeries::clicked(const QPointF &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries7clickedERK7QPointF(
    QAreaSeries *self,
    const QPointF *point) {
  self->clicked(*point);
}

//  void QAreaSeries::hovered(const QPointF &point, bool state)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries7hoveredERK7QPointFb(
    QAreaSeries *self,
    const QPointF *point,
    bool state) {
  self->hovered(*point, state);
}

//  void QAreaSeries::pressed(const QPointF &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries7pressedERK7QPointF(
    QAreaSeries *self,
    const QPointF *point) {
  self->pressed(*point);
}

//  void QAreaSeries::released(const QPointF &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries8releasedERK7QPointF(
    QAreaSeries *self,
    const QPointF *point) {
  self->released(*point);
}

//  void QAreaSeries::doubleClicked(const QPointF &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries13doubleClickedERK7QPointF(
    QAreaSeries *self,
    const QPointF *point) {
  self->doubleClicked(*point);
}

//  void QAreaSeries::selected()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries8selectedEv(QAreaSeries *self) {
  self->selected();
}

//  void QAreaSeries::colorChanged(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries12colorChangedE6QColor(
    QAreaSeries *self,
    const QColor *color) {
  self->colorChanged(*color);
}

//  void QAreaSeries::borderColorChanged(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries18borderColorChangedE6QColor(
    QAreaSeries *self,
    const QColor *color) {
  self->borderColorChanged(*color);
}

//  void QAreaSeries::pointLabelsFormatChanged(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries24pointLabelsFormatChangedERK7QString(
    QAreaSeries *self,
    const QString *format) {
  self->pointLabelsFormatChanged(*format);
}

//  void QAreaSeries::pointLabelsVisibilityChanged(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries28pointLabelsVisibilityChangedEb(
    QAreaSeries *self,
    bool visible) {
  self->pointLabelsVisibilityChanged(visible);
}

//  void QAreaSeries::pointLabelsFontChanged(const QFont &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries22pointLabelsFontChangedERK5QFont(
    QAreaSeries *self,
    const QFont *font) {
  self->pointLabelsFontChanged(*font);
}

//  void QAreaSeries::pointLabelsColorChanged(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries23pointLabelsColorChangedERK6QColor(
    QAreaSeries *self,
    const QColor *color) {
  self->pointLabelsColorChanged(*color);
}

//  void QAreaSeries::pointLabelsClippingChanged(bool clipping)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries26pointLabelsClippingChangedEb(
    QAreaSeries *self,
    bool clipping) {
  self->pointLabelsClippingChanged(clipping);
}

//  a Python function taken by a CuteQAreaSeries, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAreaSeries(
    QAreaSeries *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAreaSeries *>(self)->take(key, call);
}

//  the method list moc wrote for QAreaSeries, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAreaSeries() {
  return &QAreaSeries::staticMetaObject;
}

//  QAbstractSeries::SeriesType QAreaSeries::type() const
extern "C" Q_DECL_EXPORT
QAbstractSeries::SeriesType ritual_own_ZNK11QAreaSeries4typeEv(
    const QAreaSeries *self) {
  return self->QAreaSeries::type();
}

#endif  // QT_CONFIG(charts_area_chart)
