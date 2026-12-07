//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qwidget.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qwidget.h>

//  QWidgetData::~QWidgetData()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QWidgetDataD1Ev(QWidgetData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>
#include <QtGui/qpalette.h>
#include <QtGui/qfont.h>

//  QWidgetData::QWidgetData()
extern "C" Q_DECL_EXPORT
QWidgetData *ritual_ZN11QWidgetDataC1Ev() {
  return new QWidgetData();
}

//  QWidgetData::QWidgetData(const QWidgetData &other)
extern "C" Q_DECL_EXPORT
QWidgetData *ritual_ZN11QWidgetDataC1ERKS_(const QWidgetData *other) {
  return new QWidgetData(*other);
}

//  reads the data member WId QWidgetData::winid
extern "C" Q_DECL_EXPORT
WId ritual_get_11QWidgetData5winid(QWidgetData *self) {
  return self->winid;
}

//  writes the data member WId QWidgetData::winid
extern "C" Q_DECL_EXPORT
void ritual_set_11QWidgetData5winid(QWidgetData *self, WId value) {
  self->winid = value;
}

//  reads the data member uint QWidgetData::widget_attributes
extern "C" Q_DECL_EXPORT
uint ritual_get_11QWidgetData17widget_attributes(QWidgetData *self) {
  return self->widget_attributes;
}

//  writes the data member uint QWidgetData::widget_attributes
extern "C" Q_DECL_EXPORT
void ritual_set_11QWidgetData17widget_attributes(
    QWidgetData *self,
    uint value) {
  self->widget_attributes = value;
}

//  reads the data member Qt::WindowFlags QWidgetData::window_flags
extern "C" Q_DECL_EXPORT
int ritual_get_11QWidgetData12window_flags(QWidgetData *self) {
  return static_cast<int>(self->window_flags.toInt());
}

//  writes the data member Qt::WindowFlags QWidgetData::window_flags
extern "C" Q_DECL_EXPORT
void ritual_set_11QWidgetData12window_flags(QWidgetData *self, int value) {
  self->window_flags = QFlags<Qt::WindowType>::fromInt(value);
}

//  reads the data member uint QWidgetData::window_state
extern "C" Q_DECL_EXPORT
uint ritual_get_11QWidgetData12window_state(QWidgetData *self) {
  return self->window_state;
}

//  writes the data member uint QWidgetData::window_state
extern "C" Q_DECL_EXPORT
void ritual_set_11QWidgetData12window_state(QWidgetData *self, uint value) {
  self->window_state = value;
}

//  reads the data member uint QWidgetData::focus_policy
extern "C" Q_DECL_EXPORT
uint ritual_get_11QWidgetData12focus_policy(QWidgetData *self) {
  return self->focus_policy;
}

//  writes the data member uint QWidgetData::focus_policy
extern "C" Q_DECL_EXPORT
void ritual_set_11QWidgetData12focus_policy(QWidgetData *self, uint value) {
  self->focus_policy = value;
}

//  reads the data member uint QWidgetData::sizehint_forced
extern "C" Q_DECL_EXPORT
uint ritual_get_11QWidgetData15sizehint_forced(QWidgetData *self) {
  return self->sizehint_forced;
}

//  writes the data member uint QWidgetData::sizehint_forced
extern "C" Q_DECL_EXPORT
void ritual_set_11QWidgetData15sizehint_forced(
    QWidgetData *self,
    uint value) {
  self->sizehint_forced = value;
}

//  reads the data member uint QWidgetData::is_closing
extern "C" Q_DECL_EXPORT
uint ritual_get_11QWidgetData10is_closing(QWidgetData *self) {
  return self->is_closing;
}

//  writes the data member uint QWidgetData::is_closing
extern "C" Q_DECL_EXPORT
void ritual_set_11QWidgetData10is_closing(QWidgetData *self, uint value) {
  self->is_closing = value;
}

//  reads the data member uint QWidgetData::in_show
extern "C" Q_DECL_EXPORT
uint ritual_get_11QWidgetData7in_show(QWidgetData *self) {
  return self->in_show;
}

//  writes the data member uint QWidgetData::in_show
extern "C" Q_DECL_EXPORT
void ritual_set_11QWidgetData7in_show(QWidgetData *self, uint value) {
  self->in_show = value;
}

//  reads the data member uint QWidgetData::in_set_window_state
extern "C" Q_DECL_EXPORT
uint ritual_get_11QWidgetData19in_set_window_state(QWidgetData *self) {
  return self->in_set_window_state;
}

//  writes the data member uint QWidgetData::in_set_window_state
extern "C" Q_DECL_EXPORT
void ritual_set_11QWidgetData19in_set_window_state(
    QWidgetData *self,
    uint value) {
  self->in_set_window_state = value;
}

//  reads the data member uint QWidgetData::fstrut_dirty
extern "C" Q_DECL_EXPORT
uint ritual_get_11QWidgetData12fstrut_dirty(QWidgetData *self) {
  return self->fstrut_dirty;
}

//  writes the data member uint QWidgetData::fstrut_dirty
extern "C" Q_DECL_EXPORT
void ritual_set_11QWidgetData12fstrut_dirty(QWidgetData *self, uint value) {
  self->fstrut_dirty = value;
}

//  reads the data member uint QWidgetData::context_menu_policy
extern "C" Q_DECL_EXPORT
uint ritual_get_11QWidgetData19context_menu_policy(QWidgetData *self) {
  return self->context_menu_policy;
}

//  writes the data member uint QWidgetData::context_menu_policy
extern "C" Q_DECL_EXPORT
void ritual_set_11QWidgetData19context_menu_policy(
    QWidgetData *self,
    uint value) {
  self->context_menu_policy = value;
}

//  reads the data member uint QWidgetData::window_modality
extern "C" Q_DECL_EXPORT
uint ritual_get_11QWidgetData15window_modality(QWidgetData *self) {
  return self->window_modality;
}

//  writes the data member uint QWidgetData::window_modality
extern "C" Q_DECL_EXPORT
void ritual_set_11QWidgetData15window_modality(
    QWidgetData *self,
    uint value) {
  self->window_modality = value;
}

//  reads the data member uint QWidgetData::in_destructor
extern "C" Q_DECL_EXPORT
uint ritual_get_11QWidgetData13in_destructor(QWidgetData *self) {
  return self->in_destructor;
}

//  writes the data member uint QWidgetData::in_destructor
extern "C" Q_DECL_EXPORT
void ritual_set_11QWidgetData13in_destructor(QWidgetData *self, uint value) {
  self->in_destructor = value;
}

//  reads the data member uint QWidgetData::unused
extern "C" Q_DECL_EXPORT
uint ritual_get_11QWidgetData6unused(QWidgetData *self) {
  return self->unused;
}

//  writes the data member uint QWidgetData::unused
extern "C" Q_DECL_EXPORT
void ritual_set_11QWidgetData6unused(QWidgetData *self, uint value) {
  self->unused = value;
}

//  reads the data member QRect QWidgetData::crect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_11QWidgetData5crect(QWidgetData *self) {
  return &self->crect;
}

//  writes the data member QRect QWidgetData::crect
extern "C" Q_DECL_EXPORT
void ritual_set_11QWidgetData5crect(QWidgetData *self, const QRect *value) {
  self->crect = *value;
}

//  reads the data member QPalette QWidgetData::pal
extern "C" Q_DECL_EXPORT
QPalette *ritual_get_11QWidgetData3pal(QWidgetData *self) {
  return &self->pal;
}

//  writes the data member QPalette QWidgetData::pal
extern "C" Q_DECL_EXPORT
void ritual_set_11QWidgetData3pal(QWidgetData *self, const QPalette *value) {
  self->pal = *value;
}

//  reads the data member QFont QWidgetData::fnt
extern "C" Q_DECL_EXPORT
QFont *ritual_get_11QWidgetData3fnt(QWidgetData *self) {
  return &self->fnt;
}

//  writes the data member QFont QWidgetData::fnt
extern "C" Q_DECL_EXPORT
void ritual_set_11QWidgetData3fnt(QWidgetData *self, const QFont *value) {
  self->fnt = *value;
}

//  reads the data member QRect QWidgetData::wrect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_11QWidgetData5wrect(QWidgetData *self) {
  return &self->wrect;
}

//  writes the data member QRect QWidgetData::wrect
extern "C" Q_DECL_EXPORT
void ritual_set_11QWidgetData5wrect(QWidgetData *self, const QRect *value) {
  self->wrect = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWidgetData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWidgetData() {
  return new QMetaType(QMetaType::fromType<QWidgetData>());
}
