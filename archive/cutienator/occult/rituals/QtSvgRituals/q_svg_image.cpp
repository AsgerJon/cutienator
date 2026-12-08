//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvggraphics_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvggraphics_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QSvgImage that Python can take functions over in. Every QSvgImage
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgImageCall0)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgImageCall1)(const void *, int *);
typedef const QRectF * (*CuteQSvgImageCall2)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgImageCall3)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgImageCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgImageCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgImageCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgImageCall7)(const void *, int *);
typedef bool (*CuteQSvgImageCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
class CuteQSvgImage : public QSvgImage {
public:
  using QSvgImage::QSvgImage;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode15decoratedBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode22requiresGroupRenderingEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates")) {
      taken[8] = call;
      return true;
    }
    return false;
  }

  //  void QSvgImage::drawCommand(QPainter *p, QSvgExtraStates &states)
  void drawCommand(QPainter *p, QSvgExtraStates &states) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgImageCall0 call = reinterpret_cast<CuteQSvgImageCall0>(taken[0]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgImage::drawCommand(p, states);
  }

  //  Type QSvgImage::type() const
  QSvgNode::Type type() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgImageCall1 call = reinterpret_cast<CuteQSvgImageCall1>(taken[1]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgImage::type();
  }

  //  QRectF QSvgImage::internalBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgImageCall2 call = reinterpret_cast<CuteQSvgImageCall2>(taken[2]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgImage::internalBounds(p, states);
  }

  //  bool QSvgNode::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgImageCall3 call = reinterpret_cast<CuteQSvgImageCall3>(taken[3]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgNode::separateFillStroke(a0, a1);
  }

  //  QRectF QSvgNode::internalFastBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalFastBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQSvgImageCall4 call = reinterpret_cast<CuteQSvgImageCall4>(taken[4]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::internalFastBounds(p, states);
  }

  //  QRectF QSvgNode::decoratedInternalBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQSvgImageCall5 call = reinterpret_cast<CuteQSvgImageCall5>(taken[5]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedInternalBounds(p, states);
  }

  //  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[6]) {
      int handled = 0;
      CuteQSvgImageCall6 call = reinterpret_cast<CuteQSvgImageCall6>(taken[6]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQSvgImageCall7 call = reinterpret_cast<CuteQSvgImageCall7>(taken[7]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgNode::requiresGroupRendering();
  }

  //  bool QSvgNode::shouldDrawNode(QPainter *p, QSvgExtraStates &states)
  //      const
  bool shouldDrawNode(QPainter *p, QSvgExtraStates &states) const override {
    if (taken[8]) {
      int handled = 0;
      CuteQSvgImageCall8 call = reinterpret_cast<CuteQSvgImageCall8>(taken[8]);
      bool given = call(this, p, &states, &handled);
      if (handled) return given;
    }
    return QSvgNode::shouldDrawNode(p, states);
  }
};

//  QSvgImage::QSvgImage(QSvgNode *parent, const QImage &image, const QString
//      &filename, const QRectF &bounds)
extern "C" Q_DECL_EXPORT
QSvgImage *ritual_ZN9QSvgImageC1EP8QSvgNodeRK6QImageRK7QStringRK6QRectF(
    QSvgNode *parent,
    const QImage *image,
    const QString *filename,
    const QRectF *bounds) {
  return new CuteQSvgImage(parent, *image, *filename, *bounds);
}

//  QSvgImage::~QSvgImage()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSvgImageD1Ev(QSvgImage *self) {
  delete self;
}

//  void QSvgImage::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSvgImage11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgImage *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->drawCommand(p, *states);
}

//  Type QSvgImage::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK9QSvgImage4typeEv(const QSvgImage *self) {
  return self->type();
}

//  QRectF QSvgImage::internalBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK9QSvgImage14internalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgImage *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->internalBounds(p, *states));
}

//  QRectF QSvgImage::rect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK9QSvgImage4rectEv(const QSvgImage *self) {
  return new QRectF(self->rect());
}

//  const QImage &QSvgImage::image() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK9QSvgImage5imageEv(const QSvgImage *self) {
  return new QImage(self->image());
}

//  QString QSvgImage::filename() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QSvgImage8filenameEv(const QSvgImage *self) {
  return new QString(self->filename());
}

//  a Python function taken by a CuteQSvgImage, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgImage(QSvgImage *self, const char *key, void *call) {
  return static_cast<CuteQSvgImage *>(self)->take(key, call);
}

//  Type QSvgImage::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK9QSvgImage4typeEv(const QSvgImage *self) {
  return self->QSvgImage::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QSvgImage::m_filename
extern "C" Q_DECL_EXPORT
QString *ritual_get_9QSvgImage10m_filename(QSvgImage *self) {
  return new QString(self->m_filename);
}

//  writes the data member QString QSvgImage::m_filename
extern "C" Q_DECL_EXPORT
void ritual_set_9QSvgImage10m_filename(
    QSvgImage *self,
    const QString *value) {
  self->m_filename = *value;
}

//  reads the data member QImage QSvgImage::m_image
extern "C" Q_DECL_EXPORT
QImage *ritual_get_9QSvgImage7m_image(QSvgImage *self) {
  return &self->m_image;
}

//  writes the data member QImage QSvgImage::m_image
extern "C" Q_DECL_EXPORT
void ritual_set_9QSvgImage7m_image(QSvgImage *self, const QImage *value) {
  self->m_image = *value;
}

//  reads the data member QRectF QSvgImage::m_bounds
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_9QSvgImage8m_bounds(QSvgImage *self) {
  return &self->m_bounds;
}

//  writes the data member QRectF QSvgImage::m_bounds
extern "C" Q_DECL_EXPORT
void ritual_set_9QSvgImage8m_bounds(QSvgImage *self, const QRectF *value) {
  self->m_bounds = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgImage::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QSvgImage11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgImage *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->QSvgImage::drawCommand(p, *states);
}

//  QRectF QSvgImage::internalBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK9QSvgImage14internalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgImage *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgImage::internalBounds(p, *states));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgImage, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgImage() {
  return new QMetaType(QMetaType::fromType<QSvgImage>());
}
