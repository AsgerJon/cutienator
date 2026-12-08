//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmldelegatecomponent_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmldelegatecomponent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>

//  const QMetaObject *QQmlDelegateChoice::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QQmlDelegateChoice10metaObjectEv(
    const QQmlDelegateChoice *self) {
  return self->metaObject();
}

//  void *QQmlDelegateChoice::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QQmlDelegateChoice11qt_metacastEPKc(
    QQmlDelegateChoice *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlDelegateChoice::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QQmlDelegateChoice11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlDelegateChoice *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQmlDelegateChoice::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QQmlDelegateChoice2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlDelegateChoice::tr(s, c, n));
}

//  QVariant QQmlDelegateChoice::roleValue() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK18QQmlDelegateChoice9roleValueEv(
    const QQmlDelegateChoice *self) {
  return new QVariant(self->roleValue());
}

//  void QQmlDelegateChoice::setRoleValue(const QVariant &roleValue)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlDelegateChoice12setRoleValueERK8QVariant(
    QQmlDelegateChoice *self,
    const QVariant *roleValue) {
  self->setRoleValue(*roleValue);
}

//  int QQmlDelegateChoice::row() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QQmlDelegateChoice3rowEv(const QQmlDelegateChoice *self) {
  return self->row();
}

//  void QQmlDelegateChoice::setRow(int r)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlDelegateChoice6setRowEi(
    QQmlDelegateChoice *self,
    int r) {
  self->setRow(r);
}

//  int QQmlDelegateChoice::column() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QQmlDelegateChoice6columnEv(const QQmlDelegateChoice *self) {
  return self->column();
}

//  void QQmlDelegateChoice::setColumn(int c)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlDelegateChoice9setColumnEi(
    QQmlDelegateChoice *self,
    int c) {
  self->setColumn(c);
}

//  QQmlComponent *QQmlDelegateChoice::delegate() const
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_ZNK18QQmlDelegateChoice8delegateEv(
    const QQmlDelegateChoice *self) {
  return self->delegate();
}

//  void QQmlDelegateChoice::setDelegate(QQmlComponent *delegate)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlDelegateChoice11setDelegateEP13QQmlComponent(
    QQmlDelegateChoice *self,
    QQmlComponent *delegate) {
  self->setDelegate(delegate);
}

//  bool QQmlDelegateChoice::match(int row, int column, const QVariant
//      &value) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlDelegateChoice5matchEiiRK8QVariant(
    const QQmlDelegateChoice *self,
    int row,
    int column,
    const QVariant *value) {
  return self->match(row, column, *value);
}

//  void QQmlDelegateChoice::roleValueChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlDelegateChoice16roleValueChangedEv(
    QQmlDelegateChoice *self) {
  self->roleValueChanged();
}

//  void QQmlDelegateChoice::rowChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlDelegateChoice10rowChangedEv(QQmlDelegateChoice *self) {
  self->rowChanged();
}

//  void QQmlDelegateChoice::indexChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlDelegateChoice12indexChangedEv(
    QQmlDelegateChoice *self) {
  self->indexChanged();
}

//  void QQmlDelegateChoice::columnChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlDelegateChoice13columnChangedEv(
    QQmlDelegateChoice *self) {
  self->columnChanged();
}

//  void QQmlDelegateChoice::delegateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlDelegateChoice15delegateChangedEv(
    QQmlDelegateChoice *self) {
  self->delegateChanged();
}

//  void QQmlDelegateChoice::changed()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlDelegateChoice7changedEv(QQmlDelegateChoice *self) {
  self->changed();
}

//  bool QQmlDelegateChoice::match(int row, int column, const QVariant
//      &value) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK18QQmlDelegateChoice5matchEiiRK8QVariant(
    const QQmlDelegateChoice *self,
    int row,
    int column,
    const QVariant *value) {
  return self->QQmlDelegateChoice::match(row, column, *value);
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
#include <QtCore/qlist.h>

//  QQmlDelegateChoice::QQmlDelegateChoice()
extern "C" Q_DECL_EXPORT
QQmlDelegateChoice *ritual_ZN18QQmlDelegateChoiceC1Ev() {
  return new QQmlDelegateChoice();
}

//  reads the data member QVariant QQmlDelegateChoice::m_value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_18QQmlDelegateChoice7m_value(QQmlDelegateChoice *self) {
  return &self->m_value;
}

//  writes the data member QVariant QQmlDelegateChoice::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlDelegateChoice7m_value(
    QQmlDelegateChoice *self,
    const QVariant *value) {
  self->m_value = *value;
}

//  reads the data member int QQmlDelegateChoice::m_row
extern "C" Q_DECL_EXPORT
int ritual_get_18QQmlDelegateChoice5m_row(QQmlDelegateChoice *self) {
  return self->m_row;
}

//  writes the data member int QQmlDelegateChoice::m_row
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlDelegateChoice5m_row(
    QQmlDelegateChoice *self,
    int value) {
  self->m_row = value;
}

//  reads the data member int QQmlDelegateChoice::m_column
extern "C" Q_DECL_EXPORT
int ritual_get_18QQmlDelegateChoice8m_column(QQmlDelegateChoice *self) {
  return self->m_column;
}

//  writes the data member int QQmlDelegateChoice::m_column
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlDelegateChoice8m_column(
    QQmlDelegateChoice *self,
    int value) {
  self->m_column = value;
}

//  reads the data member QQmlComponent * QQmlDelegateChoice::m_delegate
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_18QQmlDelegateChoice10m_delegate(
    QQmlDelegateChoice *self) {
  return self->m_delegate;
}

//  writes the data member QQmlComponent * QQmlDelegateChoice::m_delegate
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlDelegateChoice10m_delegate(
    QQmlDelegateChoice *self,
    QQmlComponent *value) {
  self->m_delegate = value;
}

//  QList<QQmlDelegateChoice *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlDelegateChoice *> *ritual_list_make_QQmlDelegateChoice_ptr() {
  return new QList<QQmlDelegateChoice *>();
}

//  void QList<QQmlDelegateChoice *>::append(const QQmlDelegateChoice *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlDelegateChoice_ptr(
    QList<QQmlDelegateChoice *> *self,
    QQmlDelegateChoice *element) {
  self->append(element);
}

//  qsizetype QList<QQmlDelegateChoice *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlDelegateChoice_ptr(
    const QList<QQmlDelegateChoice *> *self) {
  return self->size();
}

//  const QQmlDelegateChoice * &QList<QQmlDelegateChoice *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQmlDelegateChoice *ritual_list_at_QQmlDelegateChoice_ptr(
    const QList<QQmlDelegateChoice *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQmlDelegateChoice *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlDelegateChoice_ptr(
    QList<QQmlDelegateChoice *> *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  the QMetaType of QList<QQmlDelegateChoice *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlDelegateChoice_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQmlDelegateChoice *>>());
}

//  the QMetaSequence of QList<QQmlDelegateChoice *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlDelegateChoice_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlDelegateChoice *>>());
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)
