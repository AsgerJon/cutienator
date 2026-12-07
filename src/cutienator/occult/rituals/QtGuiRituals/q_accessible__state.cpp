//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qaccessible_base.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>

//  QAccessible::State::State()
extern "C" Q_DECL_EXPORT
QAccessible::State *ritual_ZN11QAccessible5StateC1Ev() {
  return new QAccessible::State();
}

//  bool operator==(const QAccessible::State &first, const QAccessible::State
//      &second)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN11QAccessible5StateES2_(
    const QAccessible::State *first,
    const QAccessible::State *second) {
  return operator==(*first, *second);
}

//  QAccessible::State::~State()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAccessible5StateD1Ev(QAccessible::State *self) {
  delete self;
}

#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)

//  QAccessible::State::State(const QAccessible::State &other)
extern "C" Q_DECL_EXPORT
QAccessible::State *ritual_ZN11QAccessible5StateC1ERKS0_(
    const QAccessible::State *other) {
  return new QAccessible::State(*other);
}

//  reads the data member quint64 QAccessible::State::disabled
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State8disabled(QAccessible::State *self) {
  return self->disabled;
}

//  writes the data member quint64 QAccessible::State::disabled
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State8disabled(
    QAccessible::State *self,
    quint64 value) {
  self->disabled = value;
}

//  reads the data member quint64 QAccessible::State::selected
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State8selected(QAccessible::State *self) {
  return self->selected;
}

//  writes the data member quint64 QAccessible::State::selected
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State8selected(
    QAccessible::State *self,
    quint64 value) {
  self->selected = value;
}

//  reads the data member quint64 QAccessible::State::focusable
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State9focusable(QAccessible::State *self) {
  return self->focusable;
}

//  writes the data member quint64 QAccessible::State::focusable
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State9focusable(
    QAccessible::State *self,
    quint64 value) {
  self->focusable = value;
}

//  reads the data member quint64 QAccessible::State::focused
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State7focused(QAccessible::State *self) {
  return self->focused;
}

//  writes the data member quint64 QAccessible::State::focused
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State7focused(
    QAccessible::State *self,
    quint64 value) {
  self->focused = value;
}

//  reads the data member quint64 QAccessible::State::pressed
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State7pressed(QAccessible::State *self) {
  return self->pressed;
}

//  writes the data member quint64 QAccessible::State::pressed
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State7pressed(
    QAccessible::State *self,
    quint64 value) {
  self->pressed = value;
}

//  reads the data member quint64 QAccessible::State::checkable
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State9checkable(QAccessible::State *self) {
  return self->checkable;
}

//  writes the data member quint64 QAccessible::State::checkable
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State9checkable(
    QAccessible::State *self,
    quint64 value) {
  self->checkable = value;
}

//  reads the data member quint64 QAccessible::State::checked
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State7checked(QAccessible::State *self) {
  return self->checked;
}

//  writes the data member quint64 QAccessible::State::checked
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State7checked(
    QAccessible::State *self,
    quint64 value) {
  self->checked = value;
}

//  reads the data member quint64 QAccessible::State::checkStateMixed
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State15checkStateMixed(
    QAccessible::State *self) {
  return self->checkStateMixed;
}

//  writes the data member quint64 QAccessible::State::checkStateMixed
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State15checkStateMixed(
    QAccessible::State *self,
    quint64 value) {
  self->checkStateMixed = value;
}

//  reads the data member quint64 QAccessible::State::readOnly
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State8readOnly(QAccessible::State *self) {
  return self->readOnly;
}

//  writes the data member quint64 QAccessible::State::readOnly
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State8readOnly(
    QAccessible::State *self,
    quint64 value) {
  self->readOnly = value;
}

//  reads the data member quint64 QAccessible::State::hotTracked
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State10hotTracked(
    QAccessible::State *self) {
  return self->hotTracked;
}

//  writes the data member quint64 QAccessible::State::hotTracked
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State10hotTracked(
    QAccessible::State *self,
    quint64 value) {
  self->hotTracked = value;
}

//  reads the data member quint64 QAccessible::State::defaultButton
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State13defaultButton(
    QAccessible::State *self) {
  return self->defaultButton;
}

//  writes the data member quint64 QAccessible::State::defaultButton
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State13defaultButton(
    QAccessible::State *self,
    quint64 value) {
  self->defaultButton = value;
}

//  reads the data member quint64 QAccessible::State::expanded
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State8expanded(QAccessible::State *self) {
  return self->expanded;
}

//  writes the data member quint64 QAccessible::State::expanded
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State8expanded(
    QAccessible::State *self,
    quint64 value) {
  self->expanded = value;
}

//  reads the data member quint64 QAccessible::State::collapsed
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State9collapsed(QAccessible::State *self) {
  return self->collapsed;
}

//  writes the data member quint64 QAccessible::State::collapsed
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State9collapsed(
    QAccessible::State *self,
    quint64 value) {
  self->collapsed = value;
}

//  reads the data member quint64 QAccessible::State::busy
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State4busy(QAccessible::State *self) {
  return self->busy;
}

//  writes the data member quint64 QAccessible::State::busy
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State4busy(
    QAccessible::State *self,
    quint64 value) {
  self->busy = value;
}

//  reads the data member quint64 QAccessible::State::expandable
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State10expandable(
    QAccessible::State *self) {
  return self->expandable;
}

//  writes the data member quint64 QAccessible::State::expandable
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State10expandable(
    QAccessible::State *self,
    quint64 value) {
  self->expandable = value;
}

//  reads the data member quint64 QAccessible::State::marqueed
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State8marqueed(QAccessible::State *self) {
  return self->marqueed;
}

//  writes the data member quint64 QAccessible::State::marqueed
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State8marqueed(
    QAccessible::State *self,
    quint64 value) {
  self->marqueed = value;
}

//  reads the data member quint64 QAccessible::State::animated
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State8animated(QAccessible::State *self) {
  return self->animated;
}

//  writes the data member quint64 QAccessible::State::animated
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State8animated(
    QAccessible::State *self,
    quint64 value) {
  self->animated = value;
}

//  reads the data member quint64 QAccessible::State::invisible
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State9invisible(QAccessible::State *self) {
  return self->invisible;
}

//  writes the data member quint64 QAccessible::State::invisible
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State9invisible(
    QAccessible::State *self,
    quint64 value) {
  self->invisible = value;
}

//  reads the data member quint64 QAccessible::State::offscreen
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State9offscreen(QAccessible::State *self) {
  return self->offscreen;
}

//  writes the data member quint64 QAccessible::State::offscreen
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State9offscreen(
    QAccessible::State *self,
    quint64 value) {
  self->offscreen = value;
}

//  reads the data member quint64 QAccessible::State::sizeable
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State8sizeable(QAccessible::State *self) {
  return self->sizeable;
}

//  writes the data member quint64 QAccessible::State::sizeable
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State8sizeable(
    QAccessible::State *self,
    quint64 value) {
  self->sizeable = value;
}

//  reads the data member quint64 QAccessible::State::movable
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State7movable(QAccessible::State *self) {
  return self->movable;
}

//  writes the data member quint64 QAccessible::State::movable
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State7movable(
    QAccessible::State *self,
    quint64 value) {
  self->movable = value;
}

//  reads the data member quint64 QAccessible::State::selfVoicing
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State11selfVoicing(
    QAccessible::State *self) {
  return self->selfVoicing;
}

//  writes the data member quint64 QAccessible::State::selfVoicing
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State11selfVoicing(
    QAccessible::State *self,
    quint64 value) {
  self->selfVoicing = value;
}

//  reads the data member quint64 QAccessible::State::selectable
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State10selectable(
    QAccessible::State *self) {
  return self->selectable;
}

//  writes the data member quint64 QAccessible::State::selectable
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State10selectable(
    QAccessible::State *self,
    quint64 value) {
  self->selectable = value;
}

//  reads the data member quint64 QAccessible::State::linked
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State6linked(QAccessible::State *self) {
  return self->linked;
}

//  writes the data member quint64 QAccessible::State::linked
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State6linked(
    QAccessible::State *self,
    quint64 value) {
  self->linked = value;
}

//  reads the data member quint64 QAccessible::State::traversed
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State9traversed(QAccessible::State *self) {
  return self->traversed;
}

//  writes the data member quint64 QAccessible::State::traversed
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State9traversed(
    QAccessible::State *self,
    quint64 value) {
  self->traversed = value;
}

//  reads the data member quint64 QAccessible::State::multiSelectable
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State15multiSelectable(
    QAccessible::State *self) {
  return self->multiSelectable;
}

//  writes the data member quint64 QAccessible::State::multiSelectable
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State15multiSelectable(
    QAccessible::State *self,
    quint64 value) {
  self->multiSelectable = value;
}

//  reads the data member quint64 QAccessible::State::extSelectable
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State13extSelectable(
    QAccessible::State *self) {
  return self->extSelectable;
}

//  writes the data member quint64 QAccessible::State::extSelectable
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State13extSelectable(
    QAccessible::State *self,
    quint64 value) {
  self->extSelectable = value;
}

//  reads the data member quint64 QAccessible::State::passwordEdit
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State12passwordEdit(
    QAccessible::State *self) {
  return self->passwordEdit;
}

//  writes the data member quint64 QAccessible::State::passwordEdit
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State12passwordEdit(
    QAccessible::State *self,
    quint64 value) {
  self->passwordEdit = value;
}

//  reads the data member quint64 QAccessible::State::hasPopup
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State8hasPopup(QAccessible::State *self) {
  return self->hasPopup;
}

//  writes the data member quint64 QAccessible::State::hasPopup
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State8hasPopup(
    QAccessible::State *self,
    quint64 value) {
  self->hasPopup = value;
}

//  reads the data member quint64 QAccessible::State::modal
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State5modal(QAccessible::State *self) {
  return self->modal;
}

//  writes the data member quint64 QAccessible::State::modal
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State5modal(
    QAccessible::State *self,
    quint64 value) {
  self->modal = value;
}

//  reads the data member quint64 QAccessible::State::active
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State6active(QAccessible::State *self) {
  return self->active;
}

//  writes the data member quint64 QAccessible::State::active
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State6active(
    QAccessible::State *self,
    quint64 value) {
  self->active = value;
}

//  reads the data member quint64 QAccessible::State::invalid
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State7invalid(QAccessible::State *self) {
  return self->invalid;
}

//  writes the data member quint64 QAccessible::State::invalid
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State7invalid(
    QAccessible::State *self,
    quint64 value) {
  self->invalid = value;
}

//  reads the data member quint64 QAccessible::State::editable
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State8editable(QAccessible::State *self) {
  return self->editable;
}

//  writes the data member quint64 QAccessible::State::editable
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State8editable(
    QAccessible::State *self,
    quint64 value) {
  self->editable = value;
}

//  reads the data member quint64 QAccessible::State::multiLine
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State9multiLine(QAccessible::State *self) {
  return self->multiLine;
}

//  writes the data member quint64 QAccessible::State::multiLine
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State9multiLine(
    QAccessible::State *self,
    quint64 value) {
  self->multiLine = value;
}

//  reads the data member quint64 QAccessible::State::selectableText
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State14selectableText(
    QAccessible::State *self) {
  return self->selectableText;
}

//  writes the data member quint64 QAccessible::State::selectableText
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State14selectableText(
    QAccessible::State *self,
    quint64 value) {
  self->selectableText = value;
}

//  reads the data member quint64 QAccessible::State::supportsAutoCompletion
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State22supportsAutoCompletion(
    QAccessible::State *self) {
  return self->supportsAutoCompletion;
}

//  writes the data member quint64 QAccessible::State::supportsAutoCompletion
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State22supportsAutoCompletion(
    QAccessible::State *self,
    quint64 value) {
  self->supportsAutoCompletion = value;
}

//  reads the data member quint64 QAccessible::State::searchEdit
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State10searchEdit(
    QAccessible::State *self) {
  return self->searchEdit;
}

//  writes the data member quint64 QAccessible::State::searchEdit
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State10searchEdit(
    QAccessible::State *self,
    quint64 value) {
  self->searchEdit = value;
}

//  reads the data member quint64 QAccessible::State::qt_reserved
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QAccessible5State11qt_reserved(
    QAccessible::State *self) {
  return self->qt_reserved;
}

//  writes the data member quint64 QAccessible::State::qt_reserved
extern "C" Q_DECL_EXPORT
void ritual_set_11QAccessible5State11qt_reserved(
    QAccessible::State *self,
    quint64 value) {
  self->qt_reserved = value;
}

#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)

//  the QMetaType of QAccessible::State, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessible_State() {
  return new QMetaType(QMetaType::fromType<QAccessible::State>());
}

#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)
