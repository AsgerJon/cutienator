//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/legendlayout_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/legendlayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>
#include <cstring>

//  Only a class built on LegendLayout may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnLegendLayout : LegendLayout {
  using LegendLayout::sizeHint;
  using LegendLayout::count;
  using LegendLayout::itemAt;
  using LegendLayout::removeAt;
};

//  A LegendLayout that Python can take functions over in. Every LegendLayout
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicsview)
typedef void (*CuteLegendLayoutCall0)(const void *, const QRectF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLegendLayoutCall1)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QSizeF * (*CuteLegendLayoutCall2)(const void *, int, const QSizeF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef int (*CuteLegendLayoutCall3)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void * (*CuteLegendLayoutCall4)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLegendLayoutCall5)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLegendLayoutCall6)(const void *, qreal *, qreal *, qreal *, qreal *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLegendLayoutCall7)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLegendLayoutCall8)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteLegendLayoutCall9)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
class CuteLegendLayout : public LegendLayout {
public:
  using LegendLayout::LegendLayout;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsLayoutItem11setGeometryERK6QRectF")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsLayout10invalidateEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem8sizeHintEN2Qt8SizeHintERK6QSizeF")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK15QGraphicsLayout5countEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK15QGraphicsLayout6itemAtEi")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsLayout8removeAtEi")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem18getContentsMarginsEPdS0_S0_S0_")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsLayoutItem14updateGeometryEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsLayout11widgetEventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem7isEmptyEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    return false;
  }

#if QT_CONFIG(graphicsview)
  //  void LegendLayout::setGeometry(const QRectF &rect)
  void setGeometry(const QRectF &rect) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteLegendLayoutCall0 cuteCall = reinterpret_cast<CuteLegendLayoutCall0>(taken[0]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
    LegendLayout::setGeometry(rect);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void LegendLayout::invalidate()
  void invalidate() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteLegendLayoutCall1 cuteCall = reinterpret_cast<CuteLegendLayoutCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    LegendLayout::invalidate();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QSizeF LegendLayout::sizeHint(Qt::SizeHint which, const QSizeF
  //      &constraint) const
  QSizeF sizeHint(
      Qt::SizeHint which,
      const QSizeF &constraint) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteLegendLayoutCall2 cuteCall = reinterpret_cast<CuteLegendLayoutCall2>(taken[2]);
      const QSizeF * cuteGiven = cuteCall(this, static_cast<int>(which), &constraint, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return LegendLayout::sizeHint(which, constraint);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  int LegendLayout::count() const
  int count() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteLegendLayoutCall3 cuteCall = reinterpret_cast<CuteLegendLayoutCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return LegendLayout::count();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QGraphicsLayoutItem *LegendLayout::itemAt(int a0) const
  QGraphicsLayoutItem *itemAt(int a0) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteLegendLayoutCall4 cuteCall = reinterpret_cast<CuteLegendLayoutCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return static_cast<QGraphicsLayoutItem *>(cuteGiven);
    }
    return LegendLayout::itemAt(a0);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void LegendLayout::removeAt(int a0)
  void removeAt(int a0) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteLegendLayoutCall5 cuteCall = reinterpret_cast<CuteLegendLayoutCall5>(taken[5]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    LegendLayout::removeAt(a0);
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
    if (taken[6]) {
      int cuteHandled = 0;
      CuteLegendLayoutCall6 cuteCall = reinterpret_cast<CuteLegendLayoutCall6>(taken[6]);
      cuteCall(this, left, top, right, bottom, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsLayout::getContentsMargins(left, top, right, bottom);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsLayout::updateGeometry()
  void updateGeometry() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteLegendLayoutCall7 cuteCall = reinterpret_cast<CuteLegendLayoutCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsLayout::updateGeometry();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsLayout::widgetEvent(QEvent *e)
  void widgetEvent(QEvent *e) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteLegendLayoutCall8 cuteCall = reinterpret_cast<CuteLegendLayoutCall8>(taken[8]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsLayout::widgetEvent(e);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsLayoutItem::isEmpty() const
  bool isEmpty() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteLegendLayoutCall9 cuteCall = reinterpret_cast<CuteLegendLayoutCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsLayoutItem::isEmpty();
  }
#endif  // QT_CONFIG(graphicsview)
};

//  LegendLayout::LegendLayout(QLegend *legend)
extern "C" Q_DECL_EXPORT
LegendLayout *ritual_ZN12LegendLayoutC1EP7QLegend(QLegend *legend) {
  return new CuteLegendLayout(legend);
}

//  LegendLayout::~LegendLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN12LegendLayoutD1Ev(LegendLayout *self) {
  delete self;
}

//  void LegendLayout::setGeometry(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN12LegendLayout11setGeometryERK6QRectF(
    LegendLayout *self,
    const QRectF *rect) {
  self->setGeometry(*rect);
}

//  void LegendLayout::setOffset(qreal x, qreal y)
extern "C" Q_DECL_EXPORT
void ritual_ZN12LegendLayout9setOffsetEdd(
    LegendLayout *self,
    qreal x,
    qreal y) {
  self->setOffset(x, y);
}

//  QPointF LegendLayout::offset() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK12LegendLayout6offsetEv(const LegendLayout *self) {
  return new QPointF(self->offset());
}

//  void LegendLayout::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN12LegendLayout10invalidateEv(LegendLayout *self) {
  self->invalidate();
}

//  QSizeF LegendLayout::sizeHint(Qt::SizeHint which, const QSizeF
//      &constraint) const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK12LegendLayout8sizeHintEN2Qt8SizeHintERK6QSizeF(
    const LegendLayout *self,
    Qt::SizeHint which,
    const QSizeF *constraint) {
  return new QSizeF(self->sizeHint(which, *constraint));
}

//  int LegendLayout::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12LegendLayout5countEv(const LegendLayout *self) {
  return self->count();
}

//  QGraphicsLayoutItem *LegendLayout::itemAt(int a0) const
extern "C" Q_DECL_EXPORT
QGraphicsLayoutItem *ritual_ZNK12LegendLayout6itemAtEi(
    const LegendLayout *self,
    int a0) {
  return self->itemAt(a0);
}

//  void LegendLayout::removeAt(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12LegendLayout8removeAtEi(LegendLayout *self, int a0) {
  self->removeAt(a0);
}

//  void LegendLayout::setAttachedGeometry(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN12LegendLayout19setAttachedGeometryERK6QRectF(
    LegendLayout *self,
    const QRectF *rect) {
  self->setAttachedGeometry(*rect);
}

//  void LegendLayout::setDettachedGeometry(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN12LegendLayout20setDettachedGeometryERK6QRectF(
    LegendLayout *self,
    const QRectF *rect) {
  self->setDettachedGeometry(*rect);
}

//  bool LegendLayout::widthLongerThan(const LegendWidthStruct *item1, const
//      LegendWidthStruct *item2)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12LegendLayout15widthLongerThanEPKNS_17LegendWidthStructES2_(
    const LegendLayout::LegendWidthStruct *item1,
    const LegendLayout::LegendWidthStruct *item2) {
  return LegendLayout::widthLongerThan(item1, item2);
}

//  a Python function taken by a CuteLegendLayout, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_LegendLayout(
    LegendLayout *self,
    const char *key,
    void *call) {
  return static_cast<CuteLegendLayout *>(self)->take(key, call);
}

//  void LegendLayout::setGeometry(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12LegendLayout11setGeometryERK6QRectF(
    LegendLayout *self,
    const QRectF *rect) {
  self->LegendLayout::setGeometry(*rect);
}

//  void LegendLayout::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12LegendLayout10invalidateEv(LegendLayout *self) {
  self->LegendLayout::invalidate();
}

//  QSizeF LegendLayout::sizeHint(Qt::SizeHint which, const QSizeF
//      &constraint) const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_own_ZNK12LegendLayout8sizeHintEN2Qt8SizeHintERK6QSizeF(
    const LegendLayout *self,
    Qt::SizeHint which,
    const QSizeF *constraint) {
  return new QSizeF(
      static_cast<const OwnLegendLayout *>(self)->OwnLegendLayout::sizeHint(
          which,
          *constraint));
}

//  int LegendLayout::count() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK12LegendLayout5countEv(const LegendLayout *self) {
  return static_cast<const OwnLegendLayout *>(self)->OwnLegendLayout::count();
}

//  QGraphicsLayoutItem *LegendLayout::itemAt(int a0) const
extern "C" Q_DECL_EXPORT
QGraphicsLayoutItem *ritual_own_ZNK12LegendLayout6itemAtEi(
    const LegendLayout *self,
    int a0) {
  return static_cast<const OwnLegendLayout *>(self)->OwnLegendLayout::itemAt(
      a0);
}

//  void LegendLayout::removeAt(int a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12LegendLayout8removeAtEi(LegendLayout *self, int a0) {
  static_cast<OwnLegendLayout *>(self)->OwnLegendLayout::removeAt(a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QLegend * LegendLayout::m_legend
extern "C" Q_DECL_EXPORT
QLegend *ritual_get_12LegendLayout8m_legend(LegendLayout *self) {
  return self->m_legend;
}

//  writes the data member QLegend * LegendLayout::m_legend
extern "C" Q_DECL_EXPORT
void ritual_set_12LegendLayout8m_legend(LegendLayout *self, QLegend *value) {
  self->m_legend = value;
}

//  reads the data member qreal LegendLayout::m_offsetX
extern "C" Q_DECL_EXPORT
qreal ritual_get_12LegendLayout9m_offsetX(LegendLayout *self) {
  return self->m_offsetX;
}

//  writes the data member qreal LegendLayout::m_offsetX
extern "C" Q_DECL_EXPORT
void ritual_set_12LegendLayout9m_offsetX(LegendLayout *self, qreal value) {
  self->m_offsetX = value;
}

//  reads the data member qreal LegendLayout::m_offsetY
extern "C" Q_DECL_EXPORT
qreal ritual_get_12LegendLayout9m_offsetY(LegendLayout *self) {
  return self->m_offsetY;
}

//  writes the data member qreal LegendLayout::m_offsetY
extern "C" Q_DECL_EXPORT
void ritual_set_12LegendLayout9m_offsetY(LegendLayout *self, qreal value) {
  self->m_offsetY = value;
}

//  reads the data member qreal LegendLayout::m_minOffsetX
extern "C" Q_DECL_EXPORT
qreal ritual_get_12LegendLayout12m_minOffsetX(LegendLayout *self) {
  return self->m_minOffsetX;
}

//  writes the data member qreal LegendLayout::m_minOffsetX
extern "C" Q_DECL_EXPORT
void ritual_set_12LegendLayout12m_minOffsetX(
    LegendLayout *self,
    qreal value) {
  self->m_minOffsetX = value;
}

//  reads the data member qreal LegendLayout::m_minOffsetY
extern "C" Q_DECL_EXPORT
qreal ritual_get_12LegendLayout12m_minOffsetY(LegendLayout *self) {
  return self->m_minOffsetY;
}

//  writes the data member qreal LegendLayout::m_minOffsetY
extern "C" Q_DECL_EXPORT
void ritual_set_12LegendLayout12m_minOffsetY(
    LegendLayout *self,
    qreal value) {
  self->m_minOffsetY = value;
}

//  reads the data member qreal LegendLayout::m_maxOffsetX
extern "C" Q_DECL_EXPORT
qreal ritual_get_12LegendLayout12m_maxOffsetX(LegendLayout *self) {
  return self->m_maxOffsetX;
}

//  writes the data member qreal LegendLayout::m_maxOffsetX
extern "C" Q_DECL_EXPORT
void ritual_set_12LegendLayout12m_maxOffsetX(
    LegendLayout *self,
    qreal value) {
  self->m_maxOffsetX = value;
}

//  reads the data member qreal LegendLayout::m_maxOffsetY
extern "C" Q_DECL_EXPORT
qreal ritual_get_12LegendLayout12m_maxOffsetY(LegendLayout *self) {
  return self->m_maxOffsetY;
}

//  writes the data member qreal LegendLayout::m_maxOffsetY
extern "C" Q_DECL_EXPORT
void ritual_set_12LegendLayout12m_maxOffsetY(
    LegendLayout *self,
    qreal value) {
  self->m_maxOffsetY = value;
}

//  reads the data member qreal LegendLayout::m_width
extern "C" Q_DECL_EXPORT
qreal ritual_get_12LegendLayout7m_width(LegendLayout *self) {
  return self->m_width;
}

//  writes the data member qreal LegendLayout::m_width
extern "C" Q_DECL_EXPORT
void ritual_set_12LegendLayout7m_width(LegendLayout *self, qreal value) {
  self->m_width = value;
}

//  reads the data member qreal LegendLayout::m_height
extern "C" Q_DECL_EXPORT
qreal ritual_get_12LegendLayout8m_height(LegendLayout *self) {
  return self->m_height;
}

//  writes the data member qreal LegendLayout::m_height
extern "C" Q_DECL_EXPORT
void ritual_set_12LegendLayout8m_height(LegendLayout *self, qreal value) {
  self->m_height = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of LegendLayout, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_LegendLayout() {
  return new QMetaType(QMetaType::fromType<LegendLayout>());
}
