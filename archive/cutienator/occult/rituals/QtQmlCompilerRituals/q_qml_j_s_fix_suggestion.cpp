//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljslogger_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljslogger_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljssourcelocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QQmlJSFixSuggestion::QQmlJSFixSuggestion()
extern "C" Q_DECL_EXPORT
QQmlJSFixSuggestion *ritual_ZN19QQmlJSFixSuggestionC1Ev() {
  return new QQmlJSFixSuggestion();
}

//  QQmlJSFixSuggestion::QQmlJSFixSuggestion(const QString &description,
//      const QQmlJS::SourceLocation &location, const QQmlJSDocumentEdit &a2)
extern "C" Q_DECL_EXPORT
QQmlJSFixSuggestion *ritual_ZN19QQmlJSFixSuggestionC1ERK7QStringRKN6QQmlJS14SourceLocationERK18QQmlJSDocumentEdit(
    const QString *description,
    const QQmlJS::SourceLocation *location,
    const QQmlJSDocumentEdit *a2) {
  return new QQmlJSFixSuggestion(*description, *location, *a2);
}

//  QQmlJSFixSuggestion::QQmlJSFixSuggestion(const QString &description,
//      const QQmlJS::SourceLocation &location, const
//      QList<QQmlJSDocumentEdit> &a2)
extern "C" Q_DECL_EXPORT
QQmlJSFixSuggestion *ritual_ZN19QQmlJSFixSuggestionC1ERK7QStringRKN6QQmlJS14SourceLocationERK5QListI18QQmlJSDocumentEditE(
    const QString *description,
    const QQmlJS::SourceLocation *location,
    const QList<QQmlJSDocumentEdit> *a2) {
  return new QQmlJSFixSuggestion(*description, *location, *a2);
}

//  QString QQmlJSFixSuggestion::description() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QQmlJSFixSuggestion11descriptionEv(
    const QQmlJSFixSuggestion *self) {
  return new QString(self->description());
}

//  QQmlJS::SourceLocation QQmlJSFixSuggestion::location() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK19QQmlJSFixSuggestion8locationEv(
    const QQmlJSFixSuggestion *self) {
  return new QQmlJS::SourceLocation(self->location());
}

//  void QQmlJSFixSuggestion::addDocumentEdit(const QQmlJSDocumentEdit
//      &documentEdit)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlJSFixSuggestion15addDocumentEditERK18QQmlJSDocumentEdit(
    QQmlJSFixSuggestion *self,
    const QQmlJSDocumentEdit *documentEdit) {
  self->addDocumentEdit(*documentEdit);
}

//  void QQmlJSFixSuggestion::setDocumentEdits(const
//      QList<QQmlJSDocumentEdit> &documentEdits)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlJSFixSuggestion16setDocumentEditsERK5QListI18QQmlJSDocumentEditE(
    QQmlJSFixSuggestion *self,
    const QList<QQmlJSDocumentEdit> *documentEdits) {
  self->setDocumentEdits(*documentEdits);
}

//  QList<QQmlJSDocumentEdit> QQmlJSFixSuggestion::documentEdits() const
extern "C" Q_DECL_EXPORT
QList<QQmlJSDocumentEdit> *ritual_ZNK19QQmlJSFixSuggestion13documentEditsEv(
    const QQmlJSFixSuggestion *self) {
  return new QList<QQmlJSDocumentEdit>(self->documentEdits());
}

//  void QQmlJSFixSuggestion::setFilename(const QString &filename)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlJSFixSuggestion11setFilenameERK7QString(
    QQmlJSFixSuggestion *self,
    const QString *filename) {
  self->setFilename(*filename);
}

//  QString QQmlJSFixSuggestion::filename() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QQmlJSFixSuggestion8filenameEv(
    const QQmlJSFixSuggestion *self) {
  return new QString(self->filename());
}

//  void QQmlJSFixSuggestion::setAutoApplicable(bool autoApply)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlJSFixSuggestion17setAutoApplicableEb(
    QQmlJSFixSuggestion *self,
    bool autoApply) {
  self->setAutoApplicable(autoApply);
}

//  bool QQmlJSFixSuggestion::isAutoApplicable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QQmlJSFixSuggestion16isAutoApplicableEv(
    const QQmlJSFixSuggestion *self) {
  return self->isAutoApplicable();
}

//  bool QQmlJSFixSuggestion::operator==(const QQmlJSFixSuggestion &a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QQmlJSFixSuggestioneqERKS_(
    const QQmlJSFixSuggestion *self,
    const QQmlJSFixSuggestion *a0) {
  return self->operator==(*a0);
}

//  bool QQmlJSFixSuggestion::operator!=(const QQmlJSFixSuggestion &a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QQmlJSFixSuggestionneERKS_(
    const QQmlJSFixSuggestion *self,
    const QQmlJSFixSuggestion *a0) {
  return self->operator!=(*a0);
}

//  QQmlJSFixSuggestion::~QQmlJSFixSuggestion()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlJSFixSuggestionD1Ev(QQmlJSFixSuggestion *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJSFixSuggestion::QQmlJSFixSuggestion(const QQmlJSFixSuggestion
//      &other)
extern "C" Q_DECL_EXPORT
QQmlJSFixSuggestion *ritual_ZN19QQmlJSFixSuggestionC1ERKS_(
    const QQmlJSFixSuggestion *other) {
  return new QQmlJSFixSuggestion(*other);
}

//  reads the data member QString QQmlJSFixSuggestion::m_description
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QQmlJSFixSuggestion13m_description(
    QQmlJSFixSuggestion *self) {
  return new QString(self->m_description);
}

//  writes the data member QString QQmlJSFixSuggestion::m_description
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSFixSuggestion13m_description(
    QQmlJSFixSuggestion *self,
    const QString *value) {
  self->m_description = *value;
}

//  reads the data member QString QQmlJSFixSuggestion::m_filename
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QQmlJSFixSuggestion10m_filename(
    QQmlJSFixSuggestion *self) {
  return new QString(self->m_filename);
}

//  writes the data member QString QQmlJSFixSuggestion::m_filename
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSFixSuggestion10m_filename(
    QQmlJSFixSuggestion *self,
    const QString *value) {
  self->m_filename = *value;
}

//  reads the data member QQmlJS::SourceLocation
//      QQmlJSFixSuggestion::m_location
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_19QQmlJSFixSuggestion10m_location(
    QQmlJSFixSuggestion *self) {
  return &self->m_location;
}

//  writes the data member QQmlJS::SourceLocation
//      QQmlJSFixSuggestion::m_location
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSFixSuggestion10m_location(
    QQmlJSFixSuggestion *self,
    const QQmlJS::SourceLocation *value) {
  self->m_location = *value;
}

//  reads the data member QList<QQmlJSDocumentEdit>
//      QQmlJSFixSuggestion::m_documentEdits
extern "C" Q_DECL_EXPORT
QList<QQmlJSDocumentEdit> *ritual_get_19QQmlJSFixSuggestion15m_documentEdits(
    QQmlJSFixSuggestion *self) {
  return &self->m_documentEdits;
}

//  writes the data member QList<QQmlJSDocumentEdit>
//      QQmlJSFixSuggestion::m_documentEdits
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSFixSuggestion15m_documentEdits(
    QQmlJSFixSuggestion *self,
    const QList<QQmlJSDocumentEdit> *value) {
  self->m_documentEdits = *value;
}

//  reads the data member bool QQmlJSFixSuggestion::m_autoApplicable
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQmlJSFixSuggestion16m_autoApplicable(
    QQmlJSFixSuggestion *self) {
  return self->m_autoApplicable;
}

//  writes the data member bool QQmlJSFixSuggestion::m_autoApplicable
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSFixSuggestion16m_autoApplicable(
    QQmlJSFixSuggestion *self,
    bool value) {
  self->m_autoApplicable = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSFixSuggestion, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSFixSuggestion() {
  return new QMetaType(QMetaType::fromType<QQmlJSFixSuggestion>());
}
