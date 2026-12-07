//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformdialoghelper.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformdialoghelper.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QMessageDialogOptions::CustomButton::CustomButton(int id, const QString
//      &label, QPlatformDialogHelper::ButtonRole role, void *button)
extern "C" Q_DECL_EXPORT
QMessageDialogOptions::CustomButton *ritual_ZN21QMessageDialogOptions12CustomButtonC1EiRK7QStringN21QPlatformDialogHelper10ButtonRoleEPv(
    int id,
    const QString *label,
    QPlatformDialogHelper::ButtonRole role,
    void *button) {
  return new QMessageDialogOptions::CustomButton(id, *label, role, button);
}

//  QMessageDialogOptions::CustomButton::~CustomButton()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMessageDialogOptions12CustomButtonD1Ev(
    QMessageDialogOptions::CustomButton *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QMessageDialogOptions::CustomButton::CustomButton(const
//      QMessageDialogOptions::CustomButton &other)
extern "C" Q_DECL_EXPORT
QMessageDialogOptions::CustomButton *ritual_ZN21QMessageDialogOptions12CustomButtonC1ERKS0_(
    const QMessageDialogOptions::CustomButton *other) {
  return new QMessageDialogOptions::CustomButton(*other);
}

//  reads the data member QString QMessageDialogOptions::CustomButton::label
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QMessageDialogOptions12CustomButton5label(
    QMessageDialogOptions::CustomButton *self) {
  return new QString(self->label);
}

//  writes the data member QString QMessageDialogOptions::CustomButton::label
extern "C" Q_DECL_EXPORT
void ritual_set_21QMessageDialogOptions12CustomButton5label(
    QMessageDialogOptions::CustomButton *self,
    const QString *value) {
  self->label = *value;
}

//  reads the data member QPlatformDialogHelper::ButtonRole
//      QMessageDialogOptions::CustomButton::role
extern "C" Q_DECL_EXPORT
QPlatformDialogHelper::ButtonRole ritual_get_21QMessageDialogOptions12CustomButton4role(
    QMessageDialogOptions::CustomButton *self) {
  return self->role;
}

//  writes the data member QPlatformDialogHelper::ButtonRole
//      QMessageDialogOptions::CustomButton::role
extern "C" Q_DECL_EXPORT
void ritual_set_21QMessageDialogOptions12CustomButton4role(
    QMessageDialogOptions::CustomButton *self,
    QPlatformDialogHelper::ButtonRole value) {
  self->role = value;
}

//  reads the data member int QMessageDialogOptions::CustomButton::id
extern "C" Q_DECL_EXPORT
int ritual_get_21QMessageDialogOptions12CustomButton2id(
    QMessageDialogOptions::CustomButton *self) {
  return self->id;
}

//  writes the data member int QMessageDialogOptions::CustomButton::id
extern "C" Q_DECL_EXPORT
void ritual_set_21QMessageDialogOptions12CustomButton2id(
    QMessageDialogOptions::CustomButton *self,
    int value) {
  self->id = value;
}

//  reads the data member void * QMessageDialogOptions::CustomButton::button
extern "C" Q_DECL_EXPORT
void *ritual_get_21QMessageDialogOptions12CustomButton6button(
    QMessageDialogOptions::CustomButton *self) {
  return self->button;
}

//  writes the data member void * QMessageDialogOptions::CustomButton::button
extern "C" Q_DECL_EXPORT
void ritual_set_21QMessageDialogOptions12CustomButton6button(
    QMessageDialogOptions::CustomButton *self,
    void *value) {
  self->button = value;
}

//  QList<QMessageDialogOptions::CustomButton>::QList()
extern "C" Q_DECL_EXPORT
QList<QMessageDialogOptions::CustomButton> *ritual_list_make_QMessageDialogOptions__CustomButton() {
  return new QList<QMessageDialogOptions::CustomButton>();
}

//  void QList<QMessageDialogOptions::CustomButton>::append(const
//      QMessageDialogOptions::CustomButton &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QMessageDialogOptions__CustomButton(
    QList<QMessageDialogOptions::CustomButton> *self,
    const QMessageDialogOptions::CustomButton *element) {
  self->append(*element);
}

//  qsizetype QList<QMessageDialogOptions::CustomButton>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QMessageDialogOptions__CustomButton(
    const QList<QMessageDialogOptions::CustomButton> *self) {
  return self->size();
}

//  const QMessageDialogOptions::CustomButton
//      &QList<QMessageDialogOptions::CustomButton>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QMessageDialogOptions::CustomButton *ritual_list_at_QMessageDialogOptions__CustomButton(
    const QList<QMessageDialogOptions::CustomButton> *self,
    long long index) {
  return new QMessageDialogOptions::CustomButton(self->at(index));
}

//  QList<QMessageDialogOptions::CustomButton>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QMessageDialogOptions__CustomButton(
    QList<QMessageDialogOptions::CustomButton> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMessageDialogOptions::CustomButton, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMessageDialogOptions_CustomButton() {
  return new QMetaType(QMetaType::fromType<QMessageDialogOptions::CustomButton>());
}

//  the QMetaType of QList<QMessageDialogOptions::CustomButton>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QMessageDialogOptions__CustomButton() {
  return new QMetaType(QMetaType::fromType<QList<QMessageDialogOptions::CustomButton>>());
}

//  the QMetaSequence of QList<QMessageDialogOptions::CustomButton>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QMessageDialogOptions__CustomButton() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QMessageDialogOptions::CustomButton>>());
}
