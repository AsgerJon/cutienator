//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/legendmoveresizehandler_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/legendmoveresizehandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>

//  LegendMoveResizeHandler::LegendMoveResizeHandler(QLegend *legend)
extern "C" Q_DECL_EXPORT
LegendMoveResizeHandler *ritual_ZN23LegendMoveResizeHandlerC1EP7QLegend(
    QLegend *legend) {
  return new LegendMoveResizeHandler(legend);
}

//  LegendMoveResizeHandler::~LegendMoveResizeHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN23LegendMoveResizeHandlerD1Ev(LegendMoveResizeHandler *self) {
  delete self;
}

//  bool LegendMoveResizeHandler::shouldShowMoveHint() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23LegendMoveResizeHandler18shouldShowMoveHintEv(
    const LegendMoveResizeHandler *self) {
  return self->shouldShowMoveHint();
}

//  void LegendMoveResizeHandler::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN23LegendMoveResizeHandler5resetEv(
    LegendMoveResizeHandler *self) {
  self->reset();
}

//  void
//      LegendMoveResizeHandler::handleMousePressEvent(QGraphicsSceneMouseEve
//      nt *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN23LegendMoveResizeHandler21handleMousePressEventEP24QGraphicsSceneMouseEvent(
    LegendMoveResizeHandler *self,
    QGraphicsSceneMouseEvent *event) {
  self->handleMousePressEvent(event);
}

//  void
//      LegendMoveResizeHandler::handleMouseMoveEvent(QGraphicsSceneMouseEven
//      t *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN23LegendMoveResizeHandler20handleMouseMoveEventEP24QGraphicsSceneMouseEvent(
    LegendMoveResizeHandler *self,
    QGraphicsSceneMouseEvent *event) {
  self->handleMouseMoveEvent(event);
}

//  void
//      LegendMoveResizeHandler::handleMouseReleaseEvent(QGraphicsSceneMouseE
//      vent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN23LegendMoveResizeHandler23handleMouseReleaseEventEP24QGraphicsSceneMouseEvent(
    LegendMoveResizeHandler *self,
    QGraphicsSceneMouseEvent *event) {
  self->handleMouseReleaseEvent(event);
}

//  void
//      LegendMoveResizeHandler::handleHoverEnterEvent(QGraphicsSceneHoverEve
//      nt *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN23LegendMoveResizeHandler21handleHoverEnterEventEP24QGraphicsSceneHoverEvent(
    LegendMoveResizeHandler *self,
    QGraphicsSceneHoverEvent *event) {
  self->handleHoverEnterEvent(event);
}

//  void
//      LegendMoveResizeHandler::handleHoverMoveEvent(QGraphicsSceneHoverEven
//      t *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN23LegendMoveResizeHandler20handleHoverMoveEventEP24QGraphicsSceneHoverEvent(
    LegendMoveResizeHandler *self,
    QGraphicsSceneHoverEvent *event) {
  self->handleHoverMoveEvent(event);
}

//  void
//      LegendMoveResizeHandler::handleHoverLeaveEvent(QGraphicsSceneHoverEve
//      nt *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN23LegendMoveResizeHandler21handleHoverLeaveEventEP24QGraphicsSceneHoverEvent(
    LegendMoveResizeHandler *self,
    QGraphicsSceneHoverEvent *event) {
  self->handleHoverLeaveEvent(event);
}

//  void LegendMoveResizeHandler::setMouseCursor()
extern "C" Q_DECL_EXPORT
void ritual_ZN23LegendMoveResizeHandler14setMouseCursorEv(
    LegendMoveResizeHandler *self) {
  self->setMouseCursor();
}

//  void LegendMoveResizeHandler::setMouseCursor(MousePosition mpos)
extern "C" Q_DECL_EXPORT
void ritual_ZN23LegendMoveResizeHandler14setMouseCursorENS_13MousePositionE(
    LegendMoveResizeHandler *self,
    LegendMoveResizeHandler::MousePosition mpos) {
  self->setMouseCursor(mpos);
}

//  void LegendMoveResizeHandler::determineMousePosition(QPointF fromPoint)
extern "C" Q_DECL_EXPORT
void ritual_ZN23LegendMoveResizeHandler22determineMousePositionE7QPointF(
    LegendMoveResizeHandler *self,
    const QPointF *fromPoint) {
  self->determineMousePosition(*fromPoint);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  LegendMoveResizeHandler::LegendMoveResizeHandler(const
//      LegendMoveResizeHandler &other)
extern "C" Q_DECL_EXPORT
LegendMoveResizeHandler *ritual_ZN23LegendMoveResizeHandlerC1ERKS_(
    const LegendMoveResizeHandler *other) {
  return new LegendMoveResizeHandler(*other);
}

//  reads the data member QLegend * LegendMoveResizeHandler::m_legend
extern "C" Q_DECL_EXPORT
QLegend *ritual_get_23LegendMoveResizeHandler8m_legend(
    LegendMoveResizeHandler *self) {
  return self->m_legend;
}

//  writes the data member QLegend * LegendMoveResizeHandler::m_legend
extern "C" Q_DECL_EXPORT
void ritual_set_23LegendMoveResizeHandler8m_legend(
    LegendMoveResizeHandler *self,
    QLegend *value) {
  self->m_legend = value;
}

//  reads the data member QPointF LegendMoveResizeHandler::m_moveOffset
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_23LegendMoveResizeHandler12m_moveOffset(
    LegendMoveResizeHandler *self) {
  return &self->m_moveOffset;
}

//  writes the data member QPointF LegendMoveResizeHandler::m_moveOffset
extern "C" Q_DECL_EXPORT
void ritual_set_23LegendMoveResizeHandler12m_moveOffset(
    LegendMoveResizeHandler *self,
    const QPointF *value) {
  self->m_moveOffset = *value;
}

//  reads the data member Action LegendMoveResizeHandler::m_action
extern "C" Q_DECL_EXPORT
LegendMoveResizeHandler::Action ritual_get_23LegendMoveResizeHandler8m_action(
    LegendMoveResizeHandler *self) {
  return self->m_action;
}

//  writes the data member Action LegendMoveResizeHandler::m_action
extern "C" Q_DECL_EXPORT
void ritual_set_23LegendMoveResizeHandler8m_action(
    LegendMoveResizeHandler *self,
    LegendMoveResizeHandler::Action value) {
  self->m_action = value;
}

//  reads the data member MousePosition LegendMoveResizeHandler::m_mode
extern "C" Q_DECL_EXPORT
LegendMoveResizeHandler::MousePosition ritual_get_23LegendMoveResizeHandler6m_mode(
    LegendMoveResizeHandler *self) {
  return self->m_mode;
}

//  writes the data member MousePosition LegendMoveResizeHandler::m_mode
extern "C" Q_DECL_EXPORT
void ritual_set_23LegendMoveResizeHandler6m_mode(
    LegendMoveResizeHandler *self,
    LegendMoveResizeHandler::MousePosition value) {
  self->m_mode = value;
}

//  reads the data member qreal LegendMoveResizeHandler::m_reattachThreshold
extern "C" Q_DECL_EXPORT
qreal ritual_get_23LegendMoveResizeHandler19m_reattachThreshold(
    LegendMoveResizeHandler *self) {
  return self->m_reattachThreshold;
}

//  writes the data member qreal LegendMoveResizeHandler::m_reattachThreshold
extern "C" Q_DECL_EXPORT
void ritual_set_23LegendMoveResizeHandler19m_reattachThreshold(
    LegendMoveResizeHandler *self,
    qreal value) {
  self->m_reattachThreshold = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of LegendMoveResizeHandler, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_LegendMoveResizeHandler() {
  return new QMetaType(QMetaType::fromType<LegendMoveResizeHandler>());
}
