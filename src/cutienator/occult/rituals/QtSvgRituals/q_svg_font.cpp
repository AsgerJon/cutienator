//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgfont_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgfont_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#include <QtCore/qstringview.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#include <QtCore/QList>
#include <QtCore/QStringView>

//  A QSvgFont that Python can take functions over in. Every QSvgFont
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQSvgFontCall0)(const void *, int *);
typedef void (*CuteQSvgFontCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFontCall2)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFontCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFontCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFontCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFontCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFontCall7)(const void *, int *);
typedef bool (*CuteQSvgFontCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
class CuteQSvgFont : public QSvgFont {
public:
  using QSvgFont::QSvgFont;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates")) {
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

  //  Type QSvgFont::type() const
  QSvgNode::Type type() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgFontCall0 call = reinterpret_cast<CuteQSvgFontCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgFont::type();
  }

  //  void QSvgFont::drawCommand(QPainter *a0, QSvgExtraStates &a1)
  void drawCommand(QPainter *a0, QSvgExtraStates &a1) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgFontCall1 call = reinterpret_cast<CuteQSvgFontCall1>(taken[1]);
      call(this, a0, &a1, &handled);
      if (handled) return;
    }
    QSvgFont::drawCommand(a0, a1);
  }

  //  bool QSvgNode::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgFontCall2 call = reinterpret_cast<CuteQSvgFontCall2>(taken[2]);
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
    if (taken[3]) {
      int handled = 0;
      CuteQSvgFontCall3 call = reinterpret_cast<CuteQSvgFontCall3>(taken[3]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::internalFastBounds(p, states);
  }

  //  QRectF QSvgNode::internalBounds(QPainter *p, QSvgExtraStates &states)
  //      const
  QRectF internalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQSvgFontCall4 call = reinterpret_cast<CuteQSvgFontCall4>(taken[4]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::internalBounds(p, states);
  }

  //  QRectF QSvgNode::decoratedInternalBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQSvgFontCall5 call = reinterpret_cast<CuteQSvgFontCall5>(taken[5]);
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
      CuteQSvgFontCall6 call = reinterpret_cast<CuteQSvgFontCall6>(taken[6]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQSvgFontCall7 call = reinterpret_cast<CuteQSvgFontCall7>(taken[7]);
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
      CuteQSvgFontCall8 call = reinterpret_cast<CuteQSvgFontCall8>(taken[8]);
      bool given = call(this, p, &states, &handled);
      if (handled) return given;
    }
    return QSvgNode::shouldDrawNode(p, states);
  }
};

//  QSvgFont::QSvgFont(qreal horizAdvX)
extern "C" Q_DECL_EXPORT
QSvgFont *ritual_ZN8QSvgFontC1Ed(qreal horizAdvX) {
  return new CuteQSvgFont(horizAdvX);
}

//  QSvgFont::~QSvgFont()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgFontD1Ev(QSvgFont *self) {
  delete self;
}

//  Type QSvgFont::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK8QSvgFont4typeEv(const QSvgFont *self) {
  return self->type();
}

//  void QSvgFont::setUnitsPerEm(qreal upem)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgFont13setUnitsPerEmEd(QSvgFont *self, qreal upem) {
  self->setUnitsPerEm(upem);
}

//  void QSvgFont::addGlyph(const QString &unicode, const QPainterPath &path,
//      qreal horizAdvX)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgFont8addGlyphERK7QStringRK12QPainterPathd(
    QSvgFont *self,
    const QString *unicode,
    const QPainterPath *path,
    qreal horizAdvX) {
  self->addGlyph(*unicode, *path, horizAdvX);
}

//  bool QSvgFont::addMissingGlyph(const QPainterPath &path, qreal horizAdvX)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QSvgFont15addMissingGlyphERK12QPainterPathd(
    QSvgFont *self,
    const QPainterPath *path,
    qreal horizAdvX) {
  return self->addMissingGlyph(*path, horizAdvX);
}

//  void QSvgFont::drawCommand(QPainter *a0, QSvgExtraStates &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgFont11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgFont *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  self->drawCommand(a0, *a1);
}

//  void QSvgFont::draw(QPainter *p, const QPointF &point, const QList<const
//      QSvgGlyph *> &glyphs, qreal pixelSize, Qt::Alignment alignment) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK8QSvgFont4drawEP8QPainterRK7QPointFRK5QListIPK9QSvgGlyphEd6QFlagsIN2Qt13AlignmentFlagEE(
    const QSvgFont *self,
    QPainter *p,
    const QPointF *point,
    const QList<const QSvgGlyph *> *glyphs,
    qreal pixelSize,
    int alignment) {
  self->draw(
      p,
      *point,
      *glyphs,
      pixelSize,
      QFlags<Qt::AlignmentFlag>::fromInt(alignment));
}

//  QRectF QSvgFont::boundingRect(QPainter *p, const QPointF &point, const
//      QList<const QSvgGlyph *> &glyphs, qreal pixelSize, Qt::Alignment
//      alignment) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK8QSvgFont12boundingRectEP8QPainterRK7QPointFRK5QListIPK9QSvgGlyphEd6QFlagsIN2Qt13AlignmentFlagEE(
    const QSvgFont *self,
    QPainter *p,
    const QPointF *point,
    const QList<const QSvgGlyph *> *glyphs,
    qreal pixelSize,
    int alignment) {
  return new QRectF(
      self->boundingRect(
          p,
          *point,
          *glyphs,
          pixelSize,
          QFlags<Qt::AlignmentFlag>::fromInt(alignment)));
}

//  const QSvgGlyph *QSvgFont::findFirstGlyphFor(QStringView text) const
extern "C" Q_DECL_EXPORT
const QSvgGlyph *ritual_ZNK8QSvgFont17findFirstGlyphForE11QStringView(
    const QSvgFont *self,
    const QString *text) {
  return self->findFirstGlyphFor(QStringView(*text));
}

//  QList<const QSvgGlyph *> QSvgFont::toGlyphs(QStringView text) const
extern "C" Q_DECL_EXPORT
QList<const QSvgGlyph *> *ritual_ZNK8QSvgFont8toGlyphsE11QStringView(
    const QSvgFont *self,
    const QString *text) {
  return new QList<const QSvgGlyph *>(self->toGlyphs(QStringView(*text)));
}

//  void QSvgFont::draw_helper(QPainter *p, const QPointF &point, const
//      QList<const QSvgGlyph *> &glyphs, qreal pixelSize, Qt::Alignment
//      alignment, QRectF *boundingRect) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK8QSvgFont11draw_helperEP8QPainterRK7QPointFRK5QListIPK9QSvgGlyphEd6QFlagsIN2Qt13AlignmentFlagEEP6QRectF(
    const QSvgFont *self,
    QPainter *p,
    const QPointF *point,
    const QList<const QSvgGlyph *> *glyphs,
    qreal pixelSize,
    int alignment,
    QRectF *boundingRect) {
  self->draw_helper(
      p,
      *point,
      *glyphs,
      pixelSize,
      QFlags<Qt::AlignmentFlag>::fromInt(alignment),
      boundingRect);
}

//  a Python function taken by a CuteQSvgFont, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgFont(QSvgFont *self, const char *key, void *call) {
  return static_cast<CuteQSvgFont *>(self)->take(key, call);
}

//  Type QSvgFont::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK8QSvgFont4typeEv(const QSvgFont *self) {
  return self->QSvgFont::type();
}

//  a QList<const QSvgGlyph *> a ritual of QSvgFont gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSvgFont__QList_const_QSvgGlyph(
    QList<const QSvgGlyph *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal QSvgFont::m_unitsPerEm
extern "C" Q_DECL_EXPORT
qreal ritual_get_8QSvgFont12m_unitsPerEm(QSvgFont *self) {
  return self->m_unitsPerEm;
}

//  writes the data member qreal QSvgFont::m_unitsPerEm
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgFont12m_unitsPerEm(QSvgFont *self, qreal value) {
  self->m_unitsPerEm = value;
}

//  reads the data member qreal QSvgFont::m_horizAdvX
extern "C" Q_DECL_EXPORT
qreal ritual_get_8QSvgFont11m_horizAdvX(QSvgFont *self) {
  return self->m_horizAdvX;
}

//  writes the data member qreal QSvgFont::m_horizAdvX
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgFont11m_horizAdvX(QSvgFont *self, qreal value) {
  self->m_horizAdvX = value;
}

//  reads the data member QList<QSvgGlyph> QSvgFont::m_glyphs
extern "C" Q_DECL_EXPORT
QList<QSvgGlyph> *ritual_get_8QSvgFont8m_glyphs(QSvgFont *self) {
  return &self->m_glyphs;
}

//  writes the data member QList<QSvgGlyph> QSvgFont::m_glyphs
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgFont8m_glyphs(
    QSvgFont *self,
    const QList<QSvgGlyph> *value) {
  self->m_glyphs = *value;
}

//  reads the data member qsizetype QSvgFont::m_firstUnscannedGlyphIdx
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_8QSvgFont24m_firstUnscannedGlyphIdx(QSvgFont *self) {
  return self->m_firstUnscannedGlyphIdx;
}

//  writes the data member qsizetype QSvgFont::m_firstUnscannedGlyphIdx
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgFont24m_firstUnscannedGlyphIdx(
    QSvgFont *self,
    qsizetype value) {
  self->m_firstUnscannedGlyphIdx = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgFont::drawCommand(QPainter *a0, QSvgExtraStates &a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QSvgFont11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgFont *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  self->QSvgFont::drawCommand(a0, *a1);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgFont, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgFont() {
  return new QMetaType(QMetaType::fromType<QSvgFont>());
}
