//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qgraphicsanchorlayout.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/qgraphicsanchorlayout.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <cstring>

//  Only a class built on QGraphicsAnchorLayout may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQGraphicsAnchorLayout : QGraphicsAnchorLayout {
  using QGraphicsAnchorLayout::sizeHint;
};

//  A QGraphicsAnchorLayout that Python can take functions over in. Every QGraphicsAnchorLayout
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsAnchorLayoutCall0)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsAnchorLayoutCall1)(const void *, const QRectF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef int (*CuteQGraphicsAnchorLayoutCall2)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void * (*CuteQGraphicsAnchorLayoutCall3)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsAnchorLayoutCall4)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QSizeF * (*CuteQGraphicsAnchorLayoutCall5)(const void *, int, const QSizeF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsAnchorLayoutCall6)(const void *, qreal *, qreal *, qreal *, qreal *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsAnchorLayoutCall7)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsAnchorLayoutCall8)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsAnchorLayoutCall9)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
class CuteQGraphicsAnchorLayout : public QGraphicsAnchorLayout {
public:
  using QGraphicsAnchorLayout::QGraphicsAnchorLayout;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsLayout8removeAtEi")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsLayoutItem11setGeometryERK6QRectF")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK15QGraphicsLayout5countEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK15QGraphicsLayout6itemAtEi")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsLayout10invalidateEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem8sizeHintEN2Qt8SizeHintERK6QSizeF")) {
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
  //  void QGraphicsAnchorLayout::removeAt(int index)
  void removeAt(int index) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGraphicsAnchorLayoutCall0 cuteCall = reinterpret_cast<CuteQGraphicsAnchorLayoutCall0>(taken[0]);
      cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsAnchorLayout::removeAt(index);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsAnchorLayout::setGeometry(const QRectF &rect)
  void setGeometry(const QRectF &rect) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQGraphicsAnchorLayoutCall1 cuteCall = reinterpret_cast<CuteQGraphicsAnchorLayoutCall1>(taken[1]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsAnchorLayout::setGeometry(rect);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  int QGraphicsAnchorLayout::count() const
  int count() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQGraphicsAnchorLayoutCall2 cuteCall = reinterpret_cast<CuteQGraphicsAnchorLayoutCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsAnchorLayout::count();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QGraphicsLayoutItem *QGraphicsAnchorLayout::itemAt(int index) const
  QGraphicsLayoutItem *itemAt(int index) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQGraphicsAnchorLayoutCall3 cuteCall = reinterpret_cast<CuteQGraphicsAnchorLayoutCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return static_cast<QGraphicsLayoutItem *>(cuteGiven);
    }
    return QGraphicsAnchorLayout::itemAt(index);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsAnchorLayout::invalidate()
  void invalidate() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQGraphicsAnchorLayoutCall4 cuteCall = reinterpret_cast<CuteQGraphicsAnchorLayoutCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsAnchorLayout::invalidate();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QSizeF QGraphicsAnchorLayout::sizeHint(Qt::SizeHint which, const
  //      QSizeF &constraint) const
  QSizeF sizeHint(
      Qt::SizeHint which,
      const QSizeF &constraint) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQGraphicsAnchorLayoutCall5 cuteCall = reinterpret_cast<CuteQGraphicsAnchorLayoutCall5>(taken[5]);
      const QSizeF * cuteGiven = cuteCall(this, static_cast<int>(which), &constraint, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsAnchorLayout::sizeHint(which, constraint);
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
      CuteQGraphicsAnchorLayoutCall6 cuteCall = reinterpret_cast<CuteQGraphicsAnchorLayoutCall6>(taken[6]);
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
      CuteQGraphicsAnchorLayoutCall7 cuteCall = reinterpret_cast<CuteQGraphicsAnchorLayoutCall7>(taken[7]);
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
      CuteQGraphicsAnchorLayoutCall8 cuteCall = reinterpret_cast<CuteQGraphicsAnchorLayoutCall8>(taken[8]);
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
      CuteQGraphicsAnchorLayoutCall9 cuteCall = reinterpret_cast<CuteQGraphicsAnchorLayoutCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsLayoutItem::isEmpty();
  }
#endif  // QT_CONFIG(graphicsview)
};

//  QGraphicsAnchorLayout::QGraphicsAnchorLayout(QGraphicsLayoutItem *parent)
extern "C" Q_DECL_EXPORT
QGraphicsAnchorLayout *ritual_ZN21QGraphicsAnchorLayoutC1EP19QGraphicsLayoutItem(
    QGraphicsLayoutItem *parent) {
  return new CuteQGraphicsAnchorLayout(parent);
}

//  QGraphicsAnchorLayout::~QGraphicsAnchorLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGraphicsAnchorLayoutD1Ev(QGraphicsAnchorLayout *self) {
  delete self;
}

//  QGraphicsAnchor *QGraphicsAnchorLayout::addAnchor(QGraphicsLayoutItem
//      *firstItem, Qt::AnchorPoint firstEdge, QGraphicsLayoutItem
//      *secondItem, Qt::AnchorPoint secondEdge)
extern "C" Q_DECL_EXPORT
QGraphicsAnchor *ritual_ZN21QGraphicsAnchorLayout9addAnchorEP19QGraphicsLayoutItemN2Qt11AnchorPointES1_S3_(
    QGraphicsAnchorLayout *self,
    QGraphicsLayoutItem *firstItem,
    Qt::AnchorPoint firstEdge,
    QGraphicsLayoutItem *secondItem,
    Qt::AnchorPoint secondEdge) {
  return self->addAnchor(firstItem, firstEdge, secondItem, secondEdge);
}

//  QGraphicsAnchor *QGraphicsAnchorLayout::anchor(QGraphicsLayoutItem
//      *firstItem, Qt::AnchorPoint firstEdge, QGraphicsLayoutItem
//      *secondItem, Qt::AnchorPoint secondEdge)
extern "C" Q_DECL_EXPORT
QGraphicsAnchor *ritual_ZN21QGraphicsAnchorLayout6anchorEP19QGraphicsLayoutItemN2Qt11AnchorPointES1_S3_(
    QGraphicsAnchorLayout *self,
    QGraphicsLayoutItem *firstItem,
    Qt::AnchorPoint firstEdge,
    QGraphicsLayoutItem *secondItem,
    Qt::AnchorPoint secondEdge) {
  return self->anchor(firstItem, firstEdge, secondItem, secondEdge);
}

//  void QGraphicsAnchorLayout::addCornerAnchors(QGraphicsLayoutItem
//      *firstItem, Qt::Corner firstCorner, QGraphicsLayoutItem *secondItem,
//      Qt::Corner secondCorner)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGraphicsAnchorLayout16addCornerAnchorsEP19QGraphicsLayoutItemN2Qt6CornerES1_S3_(
    QGraphicsAnchorLayout *self,
    QGraphicsLayoutItem *firstItem,
    Qt::Corner firstCorner,
    QGraphicsLayoutItem *secondItem,
    Qt::Corner secondCorner) {
  self->addCornerAnchors(firstItem, firstCorner, secondItem, secondCorner);
}

//  void QGraphicsAnchorLayout::addAnchors(QGraphicsLayoutItem *firstItem,
//      QGraphicsLayoutItem *secondItem, Qt::Orientations orientations)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGraphicsAnchorLayout10addAnchorsEP19QGraphicsLayoutItemS1_6QFlagsIN2Qt11OrientationEE(
    QGraphicsAnchorLayout *self,
    QGraphicsLayoutItem *firstItem,
    QGraphicsLayoutItem *secondItem,
    int orientations) {
  self->addAnchors(
      firstItem,
      secondItem,
      QFlags<Qt::Orientation>::fromInt(orientations));
}

//  void QGraphicsAnchorLayout::setHorizontalSpacing(qreal spacing)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGraphicsAnchorLayout20setHorizontalSpacingEd(
    QGraphicsAnchorLayout *self,
    qreal spacing) {
  self->setHorizontalSpacing(spacing);
}

//  void QGraphicsAnchorLayout::setVerticalSpacing(qreal spacing)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGraphicsAnchorLayout18setVerticalSpacingEd(
    QGraphicsAnchorLayout *self,
    qreal spacing) {
  self->setVerticalSpacing(spacing);
}

//  void QGraphicsAnchorLayout::setSpacing(qreal spacing)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGraphicsAnchorLayout10setSpacingEd(
    QGraphicsAnchorLayout *self,
    qreal spacing) {
  self->setSpacing(spacing);
}

//  qreal QGraphicsAnchorLayout::horizontalSpacing() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QGraphicsAnchorLayout17horizontalSpacingEv(
    const QGraphicsAnchorLayout *self) {
  return self->horizontalSpacing();
}

//  qreal QGraphicsAnchorLayout::verticalSpacing() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QGraphicsAnchorLayout15verticalSpacingEv(
    const QGraphicsAnchorLayout *self) {
  return self->verticalSpacing();
}

//  void QGraphicsAnchorLayout::removeAt(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGraphicsAnchorLayout8removeAtEi(
    QGraphicsAnchorLayout *self,
    int index) {
  self->removeAt(index);
}

//  void QGraphicsAnchorLayout::setGeometry(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGraphicsAnchorLayout11setGeometryERK6QRectF(
    QGraphicsAnchorLayout *self,
    const QRectF *rect) {
  self->setGeometry(*rect);
}

//  int QGraphicsAnchorLayout::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QGraphicsAnchorLayout5countEv(
    const QGraphicsAnchorLayout *self) {
  return self->count();
}

//  QGraphicsLayoutItem *QGraphicsAnchorLayout::itemAt(int index) const
extern "C" Q_DECL_EXPORT
QGraphicsLayoutItem *ritual_ZNK21QGraphicsAnchorLayout6itemAtEi(
    const QGraphicsAnchorLayout *self,
    int index) {
  return self->itemAt(index);
}

//  void QGraphicsAnchorLayout::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGraphicsAnchorLayout10invalidateEv(
    QGraphicsAnchorLayout *self) {
  self->invalidate();
}

//  QSizeF QGraphicsAnchorLayout::sizeHint(Qt::SizeHint which, const QSizeF
//      &constraint) const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK21QGraphicsAnchorLayout8sizeHintEN2Qt8SizeHintERK6QSizeF(
    const QGraphicsAnchorLayout *self,
    Qt::SizeHint which,
    const QSizeF *constraint) {
  return new QSizeF(self->sizeHint(which, *constraint));
}

//  QGraphicsAnchorLayoutPrivate *QGraphicsAnchorLayout::d_func()
extern "C" Q_DECL_EXPORT
QGraphicsAnchorLayoutPrivate *ritual_ZN21QGraphicsAnchorLayout6d_funcEv(
    QGraphicsAnchorLayout *self) {
  return self->d_func();
}

//  const QGraphicsAnchorLayoutPrivate *QGraphicsAnchorLayout::d_func() const
extern "C" Q_DECL_EXPORT
const QGraphicsAnchorLayoutPrivate *ritual_ZNK21QGraphicsAnchorLayout6d_funcEv(
    const QGraphicsAnchorLayout *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQGraphicsAnchorLayout, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphicsAnchorLayout(
    QGraphicsAnchorLayout *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphicsAnchorLayout *>(self)->take(key, call);
}

//  void QGraphicsAnchorLayout::removeAt(int index)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QGraphicsAnchorLayout8removeAtEi(
    QGraphicsAnchorLayout *self,
    int index) {
  self->QGraphicsAnchorLayout::removeAt(index);
}

//  void QGraphicsAnchorLayout::setGeometry(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QGraphicsAnchorLayout11setGeometryERK6QRectF(
    QGraphicsAnchorLayout *self,
    const QRectF *rect) {
  self->QGraphicsAnchorLayout::setGeometry(*rect);
}

//  int QGraphicsAnchorLayout::count() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK21QGraphicsAnchorLayout5countEv(
    const QGraphicsAnchorLayout *self) {
  return self->QGraphicsAnchorLayout::count();
}

//  QGraphicsLayoutItem *QGraphicsAnchorLayout::itemAt(int index) const
extern "C" Q_DECL_EXPORT
QGraphicsLayoutItem *ritual_own_ZNK21QGraphicsAnchorLayout6itemAtEi(
    const QGraphicsAnchorLayout *self,
    int index) {
  return self->QGraphicsAnchorLayout::itemAt(index);
}

//  void QGraphicsAnchorLayout::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QGraphicsAnchorLayout10invalidateEv(
    QGraphicsAnchorLayout *self) {
  self->QGraphicsAnchorLayout::invalidate();
}

//  QSizeF QGraphicsAnchorLayout::sizeHint(Qt::SizeHint which, const QSizeF
//      &constraint) const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_own_ZNK21QGraphicsAnchorLayout8sizeHintEN2Qt8SizeHintERK6QSizeF(
    const QGraphicsAnchorLayout *self,
    Qt::SizeHint which,
    const QSizeF *constraint) {
  return new QSizeF(
      static_cast<const OwnQGraphicsAnchorLayout *>(self)->OwnQGraphicsAnchorLayout::sizeHint(
          which,
          *constraint));
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  the QMetaType of QGraphicsAnchorLayout, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsAnchorLayout() {
  return new QMetaType(QMetaType::fromType<QGraphicsAnchorLayout>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
