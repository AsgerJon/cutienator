//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpainter_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpainter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPainterState::QPainterState()
extern "C" Q_DECL_EXPORT
QPainterState *ritual_ZN13QPainterStateC1Ev() {
  return new QPainterState();
}

//  QPainterState::QPainterState(const QPainterState *s)
extern "C" Q_DECL_EXPORT
QPainterState *ritual_ZN13QPainterStateC1EPKS_(const QPainterState *s) {
  return new QPainterState(s);
}

//  QPainterState::~QPainterState()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPainterStateD1Ev(QPainterState *self) {
  delete self;
}

//  void QPainterState::init(QPainter *p)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPainterState4initEP8QPainter(
    QPainterState *self,
    QPainter *p) {
  self->init(p);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qpoint.h>
#include <QtGui/qfont.h>
#include <QtGui/qpen.h>
#include <QtGui/qbrush.h>
#include <QtGui/qregion.h>
#include <QtGui/qpainterpath.h>
#include <QtGui/qtransform.h>
#include <QtCore/qlist.h>

//  QPainterState::QPainterState(const QPainterState &other)
extern "C" Q_DECL_EXPORT
QPainterState *ritual_ZN13QPainterStateC1ERKS_(const QPainterState *other) {
  return new QPainterState(*other);
}

//  reads the data member QPointF QPainterState::brushOrigin
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_13QPainterState11brushOrigin(QPainterState *self) {
  return &self->brushOrigin;
}

//  writes the data member QPointF QPainterState::brushOrigin
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState11brushOrigin(
    QPainterState *self,
    const QPointF *value) {
  self->brushOrigin = *value;
}

//  reads the data member QFont QPainterState::font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_13QPainterState4font(QPainterState *self) {
  return &self->font;
}

//  writes the data member QFont QPainterState::font
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState4font(
    QPainterState *self,
    const QFont *value) {
  self->font = *value;
}

//  reads the data member QFont QPainterState::deviceFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_13QPainterState10deviceFont(QPainterState *self) {
  return &self->deviceFont;
}

//  writes the data member QFont QPainterState::deviceFont
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState10deviceFont(
    QPainterState *self,
    const QFont *value) {
  self->deviceFont = *value;
}

//  reads the data member QPen QPainterState::pen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_13QPainterState3pen(QPainterState *self) {
  return &self->pen;
}

//  writes the data member QPen QPainterState::pen
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState3pen(QPainterState *self, const QPen *value) {
  self->pen = *value;
}

//  reads the data member QBrush QPainterState::brush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_13QPainterState5brush(QPainterState *self) {
  return &self->brush;
}

//  writes the data member QBrush QPainterState::brush
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState5brush(
    QPainterState *self,
    const QBrush *value) {
  self->brush = *value;
}

//  reads the data member QBrush QPainterState::bgBrush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_13QPainterState7bgBrush(QPainterState *self) {
  return &self->bgBrush;
}

//  writes the data member QBrush QPainterState::bgBrush
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState7bgBrush(
    QPainterState *self,
    const QBrush *value) {
  self->bgBrush = *value;
}

//  reads the data member QRegion QPainterState::clipRegion
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_13QPainterState10clipRegion(QPainterState *self) {
  return &self->clipRegion;
}

//  writes the data member QRegion QPainterState::clipRegion
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState10clipRegion(
    QPainterState *self,
    const QRegion *value) {
  self->clipRegion = *value;
}

//  reads the data member QPainterPath QPainterState::clipPath
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_13QPainterState8clipPath(QPainterState *self) {
  return &self->clipPath;
}

//  writes the data member QPainterPath QPainterState::clipPath
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState8clipPath(
    QPainterState *self,
    const QPainterPath *value) {
  self->clipPath = *value;
}

//  reads the data member Qt::ClipOperation QPainterState::clipOperation
extern "C" Q_DECL_EXPORT
Qt::ClipOperation ritual_get_13QPainterState13clipOperation(
    QPainterState *self) {
  return self->clipOperation;
}

//  writes the data member Qt::ClipOperation QPainterState::clipOperation
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState13clipOperation(
    QPainterState *self,
    Qt::ClipOperation value) {
  self->clipOperation = value;
}

//  reads the data member QPainter::RenderHints QPainterState::renderHints
extern "C" Q_DECL_EXPORT
int ritual_get_13QPainterState11renderHints(QPainterState *self) {
  return static_cast<int>(self->renderHints.toInt());
}

//  writes the data member QPainter::RenderHints QPainterState::renderHints
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState11renderHints(
    QPainterState *self,
    int value) {
  self->renderHints = QFlags<QPainter::RenderHint>::fromInt(value);
}

//  reads the data member QList<QPainterClipInfo> QPainterState::clipInfo
extern "C" Q_DECL_EXPORT
QList<QPainterClipInfo> *ritual_get_13QPainterState8clipInfo(
    QPainterState *self) {
  return &self->clipInfo;
}

//  writes the data member QList<QPainterClipInfo> QPainterState::clipInfo
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState8clipInfo(
    QPainterState *self,
    const QList<QPainterClipInfo> *value) {
  self->clipInfo = *value;
}

//  reads the data member QTransform QPainterState::worldMatrix
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_13QPainterState11worldMatrix(QPainterState *self) {
  return &self->worldMatrix;
}

//  writes the data member QTransform QPainterState::worldMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState11worldMatrix(
    QPainterState *self,
    const QTransform *value) {
  self->worldMatrix = *value;
}

//  reads the data member QTransform QPainterState::matrix
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_13QPainterState6matrix(QPainterState *self) {
  return &self->matrix;
}

//  writes the data member QTransform QPainterState::matrix
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState6matrix(
    QPainterState *self,
    const QTransform *value) {
  self->matrix = *value;
}

//  reads the data member QTransform QPainterState::redirectionMatrix
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_13QPainterState17redirectionMatrix(
    QPainterState *self) {
  return &self->redirectionMatrix;
}

//  writes the data member QTransform QPainterState::redirectionMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState17redirectionMatrix(
    QPainterState *self,
    const QTransform *value) {
  self->redirectionMatrix = *value;
}

//  reads the data member int QPainterState::wx
extern "C" Q_DECL_EXPORT
int ritual_get_13QPainterState2wx(QPainterState *self) {
  return self->wx;
}

//  writes the data member int QPainterState::wx
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState2wx(QPainterState *self, int value) {
  self->wx = value;
}

//  reads the data member int QPainterState::wy
extern "C" Q_DECL_EXPORT
int ritual_get_13QPainterState2wy(QPainterState *self) {
  return self->wy;
}

//  writes the data member int QPainterState::wy
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState2wy(QPainterState *self, int value) {
  self->wy = value;
}

//  reads the data member int QPainterState::ww
extern "C" Q_DECL_EXPORT
int ritual_get_13QPainterState2ww(QPainterState *self) {
  return self->ww;
}

//  writes the data member int QPainterState::ww
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState2ww(QPainterState *self, int value) {
  self->ww = value;
}

//  reads the data member int QPainterState::wh
extern "C" Q_DECL_EXPORT
int ritual_get_13QPainterState2wh(QPainterState *self) {
  return self->wh;
}

//  writes the data member int QPainterState::wh
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState2wh(QPainterState *self, int value) {
  self->wh = value;
}

//  reads the data member int QPainterState::vx
extern "C" Q_DECL_EXPORT
int ritual_get_13QPainterState2vx(QPainterState *self) {
  return self->vx;
}

//  writes the data member int QPainterState::vx
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState2vx(QPainterState *self, int value) {
  self->vx = value;
}

//  reads the data member int QPainterState::vy
extern "C" Q_DECL_EXPORT
int ritual_get_13QPainterState2vy(QPainterState *self) {
  return self->vy;
}

//  writes the data member int QPainterState::vy
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState2vy(QPainterState *self, int value) {
  self->vy = value;
}

//  reads the data member int QPainterState::vw
extern "C" Q_DECL_EXPORT
int ritual_get_13QPainterState2vw(QPainterState *self) {
  return self->vw;
}

//  writes the data member int QPainterState::vw
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState2vw(QPainterState *self, int value) {
  self->vw = value;
}

//  reads the data member int QPainterState::vh
extern "C" Q_DECL_EXPORT
int ritual_get_13QPainterState2vh(QPainterState *self) {
  return self->vh;
}

//  writes the data member int QPainterState::vh
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState2vh(QPainterState *self, int value) {
  self->vh = value;
}

//  reads the data member qreal QPainterState::opacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_13QPainterState7opacity(QPainterState *self) {
  return self->opacity;
}

//  writes the data member qreal QPainterState::opacity
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState7opacity(QPainterState *self, qreal value) {
  self->opacity = value;
}

//  reads the data member uint QPainterState::WxF
extern "C" Q_DECL_EXPORT
uint ritual_get_13QPainterState3WxF(QPainterState *self) {
  return self->WxF;
}

//  writes the data member uint QPainterState::WxF
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState3WxF(QPainterState *self, uint value) {
  self->WxF = value;
}

//  reads the data member uint QPainterState::VxF
extern "C" Q_DECL_EXPORT
uint ritual_get_13QPainterState3VxF(QPainterState *self) {
  return self->VxF;
}

//  writes the data member uint QPainterState::VxF
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState3VxF(QPainterState *self, uint value) {
  self->VxF = value;
}

//  reads the data member uint QPainterState::clipEnabled
extern "C" Q_DECL_EXPORT
uint ritual_get_13QPainterState11clipEnabled(QPainterState *self) {
  return self->clipEnabled;
}

//  writes the data member uint QPainterState::clipEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState11clipEnabled(
    QPainterState *self,
    uint value) {
  self->clipEnabled = value;
}

//  reads the data member Qt::BGMode QPainterState::bgMode
extern "C" Q_DECL_EXPORT
Qt::BGMode ritual_get_13QPainterState6bgMode(QPainterState *self) {
  return self->bgMode;
}

//  writes the data member Qt::BGMode QPainterState::bgMode
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState6bgMode(
    QPainterState *self,
    Qt::BGMode value) {
  self->bgMode = value;
}

//  reads the data member QPainter * QPainterState::painter
extern "C" Q_DECL_EXPORT
QPainter *ritual_get_13QPainterState7painter(QPainterState *self) {
  return self->painter;
}

//  writes the data member QPainter * QPainterState::painter
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState7painter(
    QPainterState *self,
    QPainter *value) {
  self->painter = value;
}

//  reads the data member Qt::LayoutDirection QPainterState::layoutDirection
extern "C" Q_DECL_EXPORT
Qt::LayoutDirection ritual_get_13QPainterState15layoutDirection(
    QPainterState *self) {
  return self->layoutDirection;
}

//  writes the data member Qt::LayoutDirection QPainterState::layoutDirection
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState15layoutDirection(
    QPainterState *self,
    Qt::LayoutDirection value) {
  self->layoutDirection = value;
}

//  reads the data member QPainter::CompositionMode
//      QPainterState::composition_mode
extern "C" Q_DECL_EXPORT
QPainter::CompositionMode ritual_get_13QPainterState16composition_mode(
    QPainterState *self) {
  return self->composition_mode;
}

//  writes the data member QPainter::CompositionMode
//      QPainterState::composition_mode
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState16composition_mode(
    QPainterState *self,
    QPainter::CompositionMode value) {
  self->composition_mode = value;
}

//  reads the data member uint QPainterState::emulationSpecifier
extern "C" Q_DECL_EXPORT
uint ritual_get_13QPainterState18emulationSpecifier(QPainterState *self) {
  return self->emulationSpecifier;
}

//  writes the data member uint QPainterState::emulationSpecifier
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState18emulationSpecifier(
    QPainterState *self,
    uint value) {
  self->emulationSpecifier = value;
}

//  reads the data member uint QPainterState::changeFlags
extern "C" Q_DECL_EXPORT
uint ritual_get_13QPainterState11changeFlags(QPainterState *self) {
  return self->changeFlags;
}

//  writes the data member uint QPainterState::changeFlags
extern "C" Q_DECL_EXPORT
void ritual_set_13QPainterState11changeFlags(
    QPainterState *self,
    uint value) {
  self->changeFlags = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPainterState, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPainterState() {
  return new QMetaType(QMetaType::fromType<QPainterState>());
}
