//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/grid_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/grid_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  qdesigner_internal::Grid::Grid()
extern "C" Q_DECL_EXPORT
qdesigner_internal::Grid *ritual_ZN18qdesigner_internal4GridC1Ev() {
  return new qdesigner_internal::Grid();
}

//  bool qdesigner_internal::Grid::fromVariantMap(const QVariantMap &vm)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal4Grid14fromVariantMapERK4QMapI7QString8QVariantE(
    qdesigner_internal::Grid *self,
    const QMap<QString, QVariant> *vm) {
  return self->fromVariantMap(*vm);
}

//  void qdesigner_internal::Grid::addToVariantMap(QVariantMap &vm, bool
//      forceKeys) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal4Grid15addToVariantMapER4QMapI7QString8QVariantEb(
    const qdesigner_internal::Grid *self,
    QVariantMap *vm,
    bool forceKeys) {
  self->addToVariantMap(*vm, forceKeys);
}

//  QVariantMap qdesigner_internal::Grid::toVariantMap(bool forceKeys) const
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_ZNK18qdesigner_internal4Grid12toVariantMapEb(
    const qdesigner_internal::Grid *self,
    bool forceKeys) {
  return new QMap<QString, QVariant>(self->toVariantMap(forceKeys));
}

//  bool qdesigner_internal::Grid::visible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal4Grid7visibleEv(
    const qdesigner_internal::Grid *self) {
  return self->visible();
}

//  void qdesigner_internal::Grid::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal4Grid10setVisibleEb(
    qdesigner_internal::Grid *self,
    bool visible) {
  self->setVisible(visible);
}

//  bool qdesigner_internal::Grid::snapX() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal4Grid5snapXEv(
    const qdesigner_internal::Grid *self) {
  return self->snapX();
}

//  void qdesigner_internal::Grid::setSnapX(bool snap)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal4Grid8setSnapXEb(
    qdesigner_internal::Grid *self,
    bool snap) {
  self->setSnapX(snap);
}

//  bool qdesigner_internal::Grid::snapY() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal4Grid5snapYEv(
    const qdesigner_internal::Grid *self) {
  return self->snapY();
}

//  void qdesigner_internal::Grid::setSnapY(bool snap)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal4Grid8setSnapYEb(
    qdesigner_internal::Grid *self,
    bool snap) {
  self->setSnapY(snap);
}

//  int qdesigner_internal::Grid::deltaX() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18qdesigner_internal4Grid6deltaXEv(
    const qdesigner_internal::Grid *self) {
  return self->deltaX();
}

//  void qdesigner_internal::Grid::setDeltaX(int dx)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal4Grid9setDeltaXEi(
    qdesigner_internal::Grid *self,
    int dx) {
  self->setDeltaX(dx);
}

//  int qdesigner_internal::Grid::deltaY() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18qdesigner_internal4Grid6deltaYEv(
    const qdesigner_internal::Grid *self) {
  return self->deltaY();
}

//  void qdesigner_internal::Grid::setDeltaY(int dy)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal4Grid9setDeltaYEi(
    qdesigner_internal::Grid *self,
    int dy) {
  self->setDeltaY(dy);
}

//  void qdesigner_internal::Grid::paint(QWidget *widget, QPaintEvent *e)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal4Grid5paintEP7QWidgetP11QPaintEvent(
    const qdesigner_internal::Grid *self,
    QWidget *widget,
    QPaintEvent *e) {
  self->paint(widget, e);
}

//  void qdesigner_internal::Grid::paint(QPainter &p, const QWidget *widget,
//      QPaintEvent *e) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal4Grid5paintER8QPainterPK7QWidgetP11QPaintEvent(
    const qdesigner_internal::Grid *self,
    QPainter *p,
    const QWidget *widget,
    QPaintEvent *e) {
  self->paint(*p, widget, e);
}

//  QPoint qdesigner_internal::Grid::snapPoint(const QPoint &p) const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK18qdesigner_internal4Grid9snapPointERK6QPoint(
    const qdesigner_internal::Grid *self,
    const QPoint *p) {
  return new QPoint(self->snapPoint(*p));
}

//  int qdesigner_internal::Grid::widgetHandleAdjustX(int x) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18qdesigner_internal4Grid19widgetHandleAdjustXEi(
    const qdesigner_internal::Grid *self,
    int x) {
  return self->widgetHandleAdjustX(x);
}

//  int qdesigner_internal::Grid::widgetHandleAdjustY(int y) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18qdesigner_internal4Grid19widgetHandleAdjustYEi(
    const qdesigner_internal::Grid *self,
    int y) {
  return self->widgetHandleAdjustY(y);
}

//  bool operator==(const Grid &lhs, const Grid &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internaleqERKNS_4GridES2_(
    const qdesigner_internal::Grid *lhs,
    const qdesigner_internal::Grid *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const Grid &lhs, const Grid &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internalneERKNS_4GridES2_(
    const qdesigner_internal::Grid *lhs,
    const qdesigner_internal::Grid *rhs) {
  return operator!=(*lhs, *rhs);
}

//  int qdesigner_internal::Grid::snapValue(int value, int grid) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18qdesigner_internal4Grid9snapValueEii(
    const qdesigner_internal::Grid *self,
    int value,
    int grid) {
  return self->snapValue(value, grid);
}

//  qdesigner_internal::Grid::~Grid()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal4GridD1Ev(qdesigner_internal::Grid *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  qdesigner_internal::Grid::Grid(const qdesigner_internal::Grid &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::Grid *ritual_ZN18qdesigner_internal4GridC1ERKS0_(
    const qdesigner_internal::Grid *other) {
  return new qdesigner_internal::Grid(*other);
}

//  reads the data member bool qdesigner_internal::Grid::m_visible
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal4Grid9m_visible(
    qdesigner_internal::Grid *self) {
  return self->m_visible;
}

//  writes the data member bool qdesigner_internal::Grid::m_visible
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal4Grid9m_visible(
    qdesigner_internal::Grid *self,
    bool value) {
  self->m_visible = value;
}

//  reads the data member bool qdesigner_internal::Grid::m_snapX
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal4Grid7m_snapX(
    qdesigner_internal::Grid *self) {
  return self->m_snapX;
}

//  writes the data member bool qdesigner_internal::Grid::m_snapX
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal4Grid7m_snapX(
    qdesigner_internal::Grid *self,
    bool value) {
  self->m_snapX = value;
}

//  reads the data member bool qdesigner_internal::Grid::m_snapY
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal4Grid7m_snapY(
    qdesigner_internal::Grid *self) {
  return self->m_snapY;
}

//  writes the data member bool qdesigner_internal::Grid::m_snapY
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal4Grid7m_snapY(
    qdesigner_internal::Grid *self,
    bool value) {
  self->m_snapY = value;
}

//  reads the data member int qdesigner_internal::Grid::m_deltaX
extern "C" Q_DECL_EXPORT
int ritual_get_18qdesigner_internal4Grid8m_deltaX(
    qdesigner_internal::Grid *self) {
  return self->m_deltaX;
}

//  writes the data member int qdesigner_internal::Grid::m_deltaX
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal4Grid8m_deltaX(
    qdesigner_internal::Grid *self,
    int value) {
  self->m_deltaX = value;
}

//  reads the data member int qdesigner_internal::Grid::m_deltaY
extern "C" Q_DECL_EXPORT
int ritual_get_18qdesigner_internal4Grid8m_deltaY(
    qdesigner_internal::Grid *self) {
  return self->m_deltaY;
}

//  writes the data member int qdesigner_internal::Grid::m_deltaY
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal4Grid8m_deltaY(
    qdesigner_internal::Grid *self,
    int value) {
  self->m_deltaY = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::Grid, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_Grid() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::Grid>());
}
