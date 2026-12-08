//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/cartesianchartlayout_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/cartesianchartlayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/chartaxiselement_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmargins.h>
#include <QtCore/qsize.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A CartesianChartLayout that Python can take functions over in. Every CartesianChartLayout
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QRectF * (*CuteCartesianChartLayoutCall0)(const void *, const QRectF *, const QList<ChartAxisElement *> *, int *);
typedef const QRectF * (*CuteCartesianChartLayoutCall1)(const void *, const QRectF *, const QList<ChartAxisElement *> *, bool, int *);
typedef void (*CuteCartesianChartLayoutCall2)(const void *, const QMargins *, int *);
typedef const QMargins * (*CuteCartesianChartLayoutCall3)(const void *, int *);
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartLayoutCall4)(const void *, const QRectF *, int *);
#endif  // QT_CONFIG(graphicsview)
typedef const QRectF * (*CuteCartesianChartLayoutCall5)(const void *, const QRectF *, ChartBackground *, bool, int *);
typedef const QRectF * (*CuteCartesianChartLayoutCall6)(const void *, const QRectF *, int *);
typedef const QRectF * (*CuteCartesianChartLayoutCall7)(const void *, const QRectF *, int *);
typedef const QRectF * (*CuteCartesianChartLayoutCall8)(const void *, const QRectF *, int *);
typedef const QRectF * (*CuteCartesianChartLayoutCall9)(const void *, const QRectF *, ChartTitle *, bool, int *);
typedef const QRectF * (*CuteCartesianChartLayoutCall10)(const void *, const QRectF *, ChartTitle *, int *);
typedef const QRectF * (*CuteCartesianChartLayoutCall11)(const void *, const QRectF *, QLegend *, bool, int *);
typedef const QRectF * (*CuteCartesianChartLayoutCall12)(const void *, const QRectF *, QLegend *, int *);
#if QT_CONFIG(graphicsview)
typedef const QSizeF * (*CuteCartesianChartLayoutCall13)(const void *, int, const QSizeF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef int (*CuteCartesianChartLayoutCall14)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void * (*CuteCartesianChartLayoutCall15)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartLayoutCall16)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartLayoutCall17)(const void *, qreal *, qreal *, qreal *, qreal *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartLayoutCall18)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartLayoutCall19)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartLayoutCall20)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteCartesianChartLayoutCall21)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
class CuteCartesianChartLayout : public CartesianChartLayout {
public:
  using CartesianChartLayout::CartesianChartLayout;
  void *taken[22] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK19AbstractChartLayout20calculateAxisMinimumERK6QRectFRK5QListIP16ChartAxisElementE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19AbstractChartLayout21calculateAxisGeometryERK6QRectFRK5QListIP16ChartAxisElementEb")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19AbstractChartLayout10setMarginsERK8QMargins")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19AbstractChartLayout7marginsEv")) {
      taken[3] = call;
      return true;
    }
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsLayoutItem11setGeometryERK6QRectF")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19AbstractChartLayout27calculateBackgroundGeometryERK6QRectFP15ChartBackgroundb")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19AbstractChartLayout26calculateBackgroundMinimumERK6QRectF")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19AbstractChartLayout24calculateContentGeometryERK6QRectF")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19AbstractChartLayout23calculateContentMinimumERK6QRectF")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19AbstractChartLayout22calculateTitleGeometryERK6QRectFP10ChartTitleb")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19AbstractChartLayout21calculateTitleMinimumERK6QRectFP10ChartTitle")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19AbstractChartLayout23calculateLegendGeometryERK6QRectFP7QLegendb")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19AbstractChartLayout22calculateLegendMinimumERK6QRectFP7QLegend")) {
      taken[12] = call;
      return true;
    }
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem8sizeHintEN2Qt8SizeHintERK6QSizeF")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK15QGraphicsLayout5countEv")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK15QGraphicsLayout6itemAtEi")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsLayout8removeAtEi")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem18getContentsMarginsEPdS0_S0_S0_")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsLayout10invalidateEv")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsLayoutItem14updateGeometryEv")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsLayout11widgetEventEP6QEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem7isEmptyEv")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    return false;
  }

  //  QRectF CartesianChartLayout::calculateAxisMinimum(const QRectF
  //      &minimum, const QList<ChartAxisElement *> &axes) const
  QRectF calculateAxisMinimum(
      const QRectF &minimum,
      const QList<ChartAxisElement *> &axes) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall0 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall0>(taken[0]);
      const QRectF * cuteGiven = cuteCall(this, &minimum, &axes, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return CartesianChartLayout::calculateAxisMinimum(minimum, axes);
  }

  //  QRectF CartesianChartLayout::calculateAxisGeometry(const QRectF
  //      &geometry, const QList<ChartAxisElement *> &axes, bool update)
  //      const
  QRectF calculateAxisGeometry(
      const QRectF &geometry,
      const QList<ChartAxisElement *> &axes,
      bool update) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall1 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall1>(taken[1]);
      const QRectF * cuteGiven = cuteCall(this, &geometry, &axes, update, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return CartesianChartLayout::calculateAxisGeometry(geometry, axes, update);
  }

  //  void AbstractChartLayout::setMargins(const QMargins &margins)
  void setMargins(const QMargins &margins) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall2 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall2>(taken[2]);
      cuteCall(this, &margins, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractChartLayout::setMargins(margins);
  }

  //  QMargins AbstractChartLayout::margins() const
  QMargins margins() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall3 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall3>(taken[3]);
      const QMargins * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return AbstractChartLayout::margins();
  }

#if QT_CONFIG(graphicsview)
  //  void AbstractChartLayout::setGeometry(const QRectF &rect)
  void setGeometry(const QRectF &rect) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall4 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall4>(taken[4]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractChartLayout::setGeometry(rect);
  }
#endif  // QT_CONFIG(graphicsview)

  //  QRectF AbstractChartLayout::calculateBackgroundGeometry(const QRectF
  //      &geometry, ChartBackground *background, bool update) const
  QRectF calculateBackgroundGeometry(
      const QRectF &geometry,
      ChartBackground *background,
      bool update) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall5 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall5>(taken[5]);
      const QRectF * cuteGiven = cuteCall(this, &geometry, background, update, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return AbstractChartLayout::calculateBackgroundGeometry(geometry, background, update);
  }

  //  QRectF AbstractChartLayout::calculateBackgroundMinimum(const QRectF
  //      &minimum) const
  QRectF calculateBackgroundMinimum(const QRectF &minimum) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall6 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall6>(taken[6]);
      const QRectF * cuteGiven = cuteCall(this, &minimum, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return AbstractChartLayout::calculateBackgroundMinimum(minimum);
  }

  //  QRectF AbstractChartLayout::calculateContentGeometry(const QRectF
  //      &geometry) const
  QRectF calculateContentGeometry(const QRectF &geometry) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall7 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall7>(taken[7]);
      const QRectF * cuteGiven = cuteCall(this, &geometry, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return AbstractChartLayout::calculateContentGeometry(geometry);
  }

  //  QRectF AbstractChartLayout::calculateContentMinimum(const QRectF
  //      &minimum) const
  QRectF calculateContentMinimum(const QRectF &minimum) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall8 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall8>(taken[8]);
      const QRectF * cuteGiven = cuteCall(this, &minimum, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return AbstractChartLayout::calculateContentMinimum(minimum);
  }

  //  QRectF AbstractChartLayout::calculateTitleGeometry(const QRectF
  //      &geometry, ChartTitle *title, bool update) const
  QRectF calculateTitleGeometry(
      const QRectF &geometry,
      ChartTitle *title,
      bool update) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall9 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall9>(taken[9]);
      const QRectF * cuteGiven = cuteCall(this, &geometry, title, update, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return AbstractChartLayout::calculateTitleGeometry(geometry, title, update);
  }

  //  QRectF AbstractChartLayout::calculateTitleMinimum(const QRectF
  //      &minimum, ChartTitle *title) const
  QRectF calculateTitleMinimum(
      const QRectF &minimum,
      ChartTitle *title) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall10 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall10>(taken[10]);
      const QRectF * cuteGiven = cuteCall(this, &minimum, title, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return AbstractChartLayout::calculateTitleMinimum(minimum, title);
  }

  //  QRectF AbstractChartLayout::calculateLegendGeometry(const QRectF
  //      &geometry, QLegend *legend, bool update) const
  QRectF calculateLegendGeometry(
      const QRectF &geometry,
      QLegend *legend,
      bool update) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall11 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall11>(taken[11]);
      const QRectF * cuteGiven = cuteCall(this, &geometry, legend, update, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return AbstractChartLayout::calculateLegendGeometry(geometry, legend, update);
  }

  //  QRectF AbstractChartLayout::calculateLegendMinimum(const QRectF
  //      &minimum, QLegend *legend) const
  QRectF calculateLegendMinimum(
      const QRectF &minimum,
      QLegend *legend) const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall12 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall12>(taken[12]);
      const QRectF * cuteGiven = cuteCall(this, &minimum, legend, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return AbstractChartLayout::calculateLegendMinimum(minimum, legend);
  }

#if QT_CONFIG(graphicsview)
  //  QSizeF AbstractChartLayout::sizeHint(Qt::SizeHint which, const QSizeF
  //      &constraint) const
  QSizeF sizeHint(
      Qt::SizeHint which,
      const QSizeF &constraint) const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall13 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall13>(taken[13]);
      const QSizeF * cuteGiven = cuteCall(this, static_cast<int>(which), &constraint, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return AbstractChartLayout::sizeHint(which, constraint);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  int AbstractChartLayout::count() const
  int count() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall14 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall14>(taken[14]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return AbstractChartLayout::count();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QGraphicsLayoutItem *AbstractChartLayout::itemAt(int a0) const
  QGraphicsLayoutItem *itemAt(int a0) const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall15 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall15>(taken[15]);
      void * cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return static_cast<QGraphicsLayoutItem *>(cuteGiven);
    }
    return AbstractChartLayout::itemAt(a0);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void AbstractChartLayout::removeAt(int a0)
  void removeAt(int a0) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall16 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall16>(taken[16]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractChartLayout::removeAt(a0);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsLayout::getContentsMargins(qreal *left, qreal *top,
  //      qreal *right, qreal *bottom) const
  void getContentsMargins(
      qreal *left,
      qreal *top,
      qreal *right,
      qreal *bottom) const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall17 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall17>(taken[17]);
      cuteCall(this, left, top, right, bottom, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsLayout::getContentsMargins(left, top, right, bottom);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsLayout::invalidate()
  void invalidate() override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall18 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall18>(taken[18]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsLayout::invalidate();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsLayout::updateGeometry()
  void updateGeometry() override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall19 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall19>(taken[19]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsLayout::updateGeometry();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsLayout::widgetEvent(QEvent *e)
  void widgetEvent(QEvent *e) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall20 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall20>(taken[20]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsLayout::widgetEvent(e);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsLayoutItem::isEmpty() const
  bool isEmpty() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteCartesianChartLayoutCall21 cuteCall = reinterpret_cast<CuteCartesianChartLayoutCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsLayoutItem::isEmpty();
  }
#endif  // QT_CONFIG(graphicsview)
};

//  CartesianChartLayout::CartesianChartLayout(ChartPresenter *presenter)
extern "C" Q_DECL_EXPORT
CartesianChartLayout *ritual_ZN20CartesianChartLayoutC1EP14ChartPresenter(
    ChartPresenter *presenter) {
  return new CuteCartesianChartLayout(presenter);
}

//  CartesianChartLayout::~CartesianChartLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN20CartesianChartLayoutD1Ev(CartesianChartLayout *self) {
  delete self;
}

//  QRectF CartesianChartLayout::calculateAxisMinimum(const QRectF &minimum,
//      const QList<ChartAxisElement *> &axes) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK20CartesianChartLayout20calculateAxisMinimumERK6QRectFRK5QListIP16ChartAxisElementE(
    const CartesianChartLayout *self,
    const QRectF *minimum,
    const QList<ChartAxisElement *> *axes) {
  return new QRectF(self->calculateAxisMinimum(*minimum, *axes));
}

//  QRectF CartesianChartLayout::calculateAxisGeometry(const QRectF
//      &geometry, const QList<ChartAxisElement *> &axes, bool update) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK20CartesianChartLayout21calculateAxisGeometryERK6QRectFRK5QListIP16ChartAxisElementEb(
    const CartesianChartLayout *self,
    const QRectF *geometry,
    const QList<ChartAxisElement *> *axes,
    bool update) {
  return new QRectF(self->calculateAxisGeometry(*geometry, *axes, update));
}

//  a Python function taken by a CuteCartesianChartLayout, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_CartesianChartLayout(
    CartesianChartLayout *self,
    const char *key,
    void *call) {
  return static_cast<CuteCartesianChartLayout *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QRectF CartesianChartLayout::calculateAxisMinimum(const QRectF &minimum,
//      const QList<ChartAxisElement *> &axes) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK20CartesianChartLayout20calculateAxisMinimumERK6QRectFRK5QListIP16ChartAxisElementE(
    const CartesianChartLayout *self,
    const QRectF *minimum,
    const QList<ChartAxisElement *> *axes) {
  return new QRectF(
      self->CartesianChartLayout::calculateAxisMinimum(
          *minimum,
          *axes));
}

//  QRectF CartesianChartLayout::calculateAxisGeometry(const QRectF
//      &geometry, const QList<ChartAxisElement *> &axes, bool update) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK20CartesianChartLayout21calculateAxisGeometryERK6QRectFRK5QListIP16ChartAxisElementEb(
    const CartesianChartLayout *self,
    const QRectF *geometry,
    const QList<ChartAxisElement *> *axes,
    bool update) {
  return new QRectF(
      self->CartesianChartLayout::calculateAxisGeometry(
          *geometry,
          *axes,
          update));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of CartesianChartLayout, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_CartesianChartLayout() {
  return new QMetaType(QMetaType::fromType<CartesianChartLayout>());
}
