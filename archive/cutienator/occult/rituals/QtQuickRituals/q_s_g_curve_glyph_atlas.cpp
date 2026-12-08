//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgcurveglyphatlas_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgcurveglyphatlas_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qrawfont.h>
#include <QtCore/qpoint.h>

//  QSGCurveGlyphAtlas::QSGCurveGlyphAtlas(const QRawFont &font)
extern "C" Q_DECL_EXPORT
QSGCurveGlyphAtlas *ritual_ZN18QSGCurveGlyphAtlasC1ERK8QRawFont(
    const QRawFont *font) {
  return new QSGCurveGlyphAtlas(*font);
}

//  QSGCurveGlyphAtlas::~QSGCurveGlyphAtlas()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSGCurveGlyphAtlasD1Ev(QSGCurveGlyphAtlas *self) {
  delete self;
}

//  void QSGCurveGlyphAtlas::populate(const QList<glyph_t> &glyphs)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSGCurveGlyphAtlas8populateERK5QListIjE(
    QSGCurveGlyphAtlas *self,
    const QList<glyph_t> *glyphs) {
  self->populate(*glyphs);
}

//  void QSGCurveGlyphAtlas::addGlyph(QSGCurveFillNode *node, glyph_t glyph,
//      const QPointF &position, qreal pixelSize) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18QSGCurveGlyphAtlas8addGlyphEP16QSGCurveFillNodejRK7QPointFd(
    const QSGCurveGlyphAtlas *self,
    QSGCurveFillNode *node,
    glyph_t glyph,
    const QPointF *position,
    qreal pixelSize) {
  self->addGlyph(node, glyph, *position, pixelSize);
}

//  void QSGCurveGlyphAtlas::addStroke(QSGCurveStrokeNode *node, glyph_t
//      glyph, const QPointF &position) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18QSGCurveGlyphAtlas9addStrokeEP18QSGCurveStrokeNodejRK7QPointF(
    const QSGCurveGlyphAtlas *self,
    QSGCurveStrokeNode *node,
    glyph_t glyph,
    const QPointF *position) {
  self->addStroke(node, glyph, *position);
}

//  qreal QSGCurveGlyphAtlas::fontSize() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QSGCurveGlyphAtlas8fontSizeEv(
    const QSGCurveGlyphAtlas *self) {
  return self->fontSize();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGCurveGlyphAtlas::QSGCurveGlyphAtlas(const QSGCurveGlyphAtlas &other)
extern "C" Q_DECL_EXPORT
QSGCurveGlyphAtlas *ritual_ZN18QSGCurveGlyphAtlasC1ERKS_(
    const QSGCurveGlyphAtlas *other) {
  return new QSGCurveGlyphAtlas(*other);
}

//  reads the data member QRawFont QSGCurveGlyphAtlas::m_font
extern "C" Q_DECL_EXPORT
QRawFont *ritual_get_18QSGCurveGlyphAtlas6m_font(QSGCurveGlyphAtlas *self) {
  return &self->m_font;
}

//  writes the data member QRawFont QSGCurveGlyphAtlas::m_font
extern "C" Q_DECL_EXPORT
void ritual_set_18QSGCurveGlyphAtlas6m_font(
    QSGCurveGlyphAtlas *self,
    const QRawFont *value) {
  self->m_font = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGCurveGlyphAtlas, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGCurveGlyphAtlas() {
  return new QMetaType(QMetaType::fromType<QSGCurveGlyphAtlas>());
}
