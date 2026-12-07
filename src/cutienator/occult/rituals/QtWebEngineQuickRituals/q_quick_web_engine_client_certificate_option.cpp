//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebengineclientcertificateselect
//  ion_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/private/qquickwebengineclientcertificateselection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qdatetime.h>

//  const QMetaObject *QQuickWebEngineClientCertificateOption::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK38QQuickWebEngineClientCertificateOption10metaObjectEv(
    const QQuickWebEngineClientCertificateOption *self) {
  return self->metaObject();
}

//  void *QQuickWebEngineClientCertificateOption::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN38QQuickWebEngineClientCertificateOption11qt_metacastEPKc(
    QQuickWebEngineClientCertificateOption *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickWebEngineClientCertificateOption::qt_metacall(QMetaObject::Call
//      a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN38QQuickWebEngineClientCertificateOption11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickWebEngineClientCertificateOption *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickWebEngineClientCertificateOption::tr(const char *s, const
//      char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN38QQuickWebEngineClientCertificateOption2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickWebEngineClientCertificateOption::tr(s, c, n));
}

//  void QQuickWebEngineClientCertificateOption::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QQuickWebEngineClientCertificateOption24qt_qmlMarker_uncreatableEv(
    QQuickWebEngineClientCertificateOption *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QString QQuickWebEngineClientCertificateOption::issuer() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK38QQuickWebEngineClientCertificateOption6issuerEv(
    const QQuickWebEngineClientCertificateOption *self) {
  return new QString(self->issuer());
}

//  QString QQuickWebEngineClientCertificateOption::subject() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK38QQuickWebEngineClientCertificateOption7subjectEv(
    const QQuickWebEngineClientCertificateOption *self) {
  return new QString(self->subject());
}

//  QDateTime QQuickWebEngineClientCertificateOption::effectiveDate() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK38QQuickWebEngineClientCertificateOption13effectiveDateEv(
    const QQuickWebEngineClientCertificateOption *self) {
  return new QDateTime(self->effectiveDate());
}

//  QDateTime QQuickWebEngineClientCertificateOption::expiryDate() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK38QQuickWebEngineClientCertificateOption10expiryDateEv(
    const QQuickWebEngineClientCertificateOption *self) {
  return new QDateTime(self->expiryDate());
}

//  bool QQuickWebEngineClientCertificateOption::isSelfSigned() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK38QQuickWebEngineClientCertificateOption12isSelfSignedEv(
    const QQuickWebEngineClientCertificateOption *self) {
  return self->isSelfSigned();
}

//  void QQuickWebEngineClientCertificateOption::select()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QQuickWebEngineClientCertificateOption6selectEv(
    QQuickWebEngineClientCertificateOption *self) {
  self->select();
}

//  QQuickWebEngineClientCertificateOption::QQuickWebEngineClientCertificateO
//      ption(QQuickWebEngineClientCertificateSelection *selection, int
//      index)
extern "C" Q_DECL_EXPORT
QQuickWebEngineClientCertificateOption *ritual_ZN38QQuickWebEngineClientCertificateOptionC1EP41QQuickWebEngineClientCertificateSelectioni(
    QQuickWebEngineClientCertificateSelection *selection,
    int index) {
  return new QQuickWebEngineClientCertificateOption(selection, index);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QQuickWebEngineClientCertificateSelection *
//      QQuickWebEngineClientCertificateOption::m_selection
extern "C" Q_DECL_EXPORT
QQuickWebEngineClientCertificateSelection *ritual_get_38QQuickWebEngineClientCertificateOption11m_selection(
    QQuickWebEngineClientCertificateOption *self) {
  return self->m_selection;
}

//  writes the data member QQuickWebEngineClientCertificateSelection *
//      QQuickWebEngineClientCertificateOption::m_selection
extern "C" Q_DECL_EXPORT
void ritual_set_38QQuickWebEngineClientCertificateOption11m_selection(
    QQuickWebEngineClientCertificateOption *self,
    QQuickWebEngineClientCertificateSelection *value) {
  self->m_selection = value;
}

//  reads the data member int QQuickWebEngineClientCertificateOption::m_index
extern "C" Q_DECL_EXPORT
int ritual_get_38QQuickWebEngineClientCertificateOption7m_index(
    QQuickWebEngineClientCertificateOption *self) {
  return self->m_index;
}

//  writes the data member int
//      QQuickWebEngineClientCertificateOption::m_index
extern "C" Q_DECL_EXPORT
void ritual_set_38QQuickWebEngineClientCertificateOption7m_index(
    QQuickWebEngineClientCertificateOption *self,
    int value) {
  self->m_index = value;
}

//  QList<QQuickWebEngineClientCertificateOption *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickWebEngineClientCertificateOption *> *ritual_list_make_QQuickWebEngineClientCertificateOption_ptr() {
  return new QList<QQuickWebEngineClientCertificateOption *>();
}

//  void QList<QQuickWebEngineClientCertificateOption *>::append(const
//      QQuickWebEngineClientCertificateOption * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickWebEngineClientCertificateOption_ptr(
    QList<QQuickWebEngineClientCertificateOption *> *self,
    QQuickWebEngineClientCertificateOption *element) {
  self->append(element);
}

//  qsizetype QList<QQuickWebEngineClientCertificateOption *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickWebEngineClientCertificateOption_ptr(
    const QList<QQuickWebEngineClientCertificateOption *> *self) {
  return self->size();
}

//  const QQuickWebEngineClientCertificateOption *
//      &QList<QQuickWebEngineClientCertificateOption *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQuickWebEngineClientCertificateOption *ritual_list_at_QQuickWebEngineClientCertificateOption_ptr(
    const QList<QQuickWebEngineClientCertificateOption *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQuickWebEngineClientCertificateOption *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickWebEngineClientCertificateOption_ptr(
    QList<QQuickWebEngineClientCertificateOption *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QQuickWebEngineClientCertificateOption *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickWebEngineClientCertificateOption_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQuickWebEngineClientCertificateOption *>>());
}

//  the QMetaSequence of QList<QQuickWebEngineClientCertificateOption *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickWebEngineClientCertificateOption_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickWebEngineClientCertificateOption *>>());
}
