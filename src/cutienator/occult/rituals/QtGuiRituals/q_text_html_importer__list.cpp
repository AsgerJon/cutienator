//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextdocumentfragment_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_TEXTHTMLPARSER)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextdocumentfragment_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qtextformat.h>

//  QTextHtmlImporter::List::List()
extern "C" Q_DECL_EXPORT
QTextHtmlImporter::List *ritual_ZN17QTextHtmlImporter4ListC1Ev() {
  return new QTextHtmlImporter::List();
}

//  reads the data member QTextListFormat QTextHtmlImporter::List::format
extern "C" Q_DECL_EXPORT
QTextListFormat *ritual_get_17QTextHtmlImporter4List6format(
    QTextHtmlImporter::List *self) {
  return &self->format;
}

//  writes the data member QTextListFormat QTextHtmlImporter::List::format
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter4List6format(
    QTextHtmlImporter::List *self,
    const QTextListFormat *value) {
  self->format = *value;
}

//  reads the data member int QTextHtmlImporter::List::listNode
extern "C" Q_DECL_EXPORT
int ritual_get_17QTextHtmlImporter4List8listNode(
    QTextHtmlImporter::List *self) {
  return self->listNode;
}

//  writes the data member int QTextHtmlImporter::List::listNode
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter4List8listNode(
    QTextHtmlImporter::List *self,
    int value) {
  self->listNode = value;
}

#endif  // !defined(QT_NO_TEXTHTMLPARSER)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_TEXTHTMLPARSER)

//  QList<QTextHtmlImporter::List>::QList()
extern "C" Q_DECL_EXPORT
QList<QTextHtmlImporter::List> *ritual_list_make_QTextHtmlImporter__List() {
  return new QList<QTextHtmlImporter::List>();
}

//  void QList<QTextHtmlImporter::List>::append(const QTextHtmlImporter::List
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTextHtmlImporter__List(
    QList<QTextHtmlImporter::List> *self,
    const QTextHtmlImporter::List *element) {
  self->append(*element);
}

//  qsizetype QList<QTextHtmlImporter::List>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTextHtmlImporter__List(
    const QList<QTextHtmlImporter::List> *self) {
  return self->size();
}

//  const QTextHtmlImporter::List
//      &QList<QTextHtmlImporter::List>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QTextHtmlImporter::List *ritual_list_at_QTextHtmlImporter__List(
    const QList<QTextHtmlImporter::List> *self,
    long long index) {
  return new QTextHtmlImporter::List(self->at(index));
}

//  QList<QTextHtmlImporter::List>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTextHtmlImporter__List(
    QList<QTextHtmlImporter::List> *self) {
  delete self;
}

#endif  // !defined(QT_NO_TEXTHTMLPARSER)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_TEXTHTMLPARSER)

//  QTextHtmlImporter::List::~List()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTextHtmlImporter4ListD1Ev(QTextHtmlImporter::List *self) {
  delete self;
}

#endif  // !defined(QT_NO_TEXTHTMLPARSER)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qtextlist.h>

#if !defined(QT_NO_TEXTHTMLPARSER)

//  reads the data member QPointer<QTextList> QTextHtmlImporter::List::list
extern "C" Q_DECL_EXPORT
QTextList *ritual_get_17QTextHtmlImporter4List4list(
    QTextHtmlImporter::List *self) {
  return (self->list).data();
}

//  writes the data member QPointer<QTextList> QTextHtmlImporter::List::list
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter4List4list(
    QTextHtmlImporter::List *self,
    QTextList *value) {
  self->list = QPointer<QTextList>(value);
}

#endif  // !defined(QT_NO_TEXTHTMLPARSER)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_TEXTHTMLPARSER)

//  the QMetaType of QTextHtmlImporter::List, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextHtmlImporter_List() {
  return new QMetaType(QMetaType::fromType<QTextHtmlImporter::List>());
}

//  the QMetaType of QList<QTextHtmlImporter::List>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTextHtmlImporter__List() {
  return new QMetaType(QMetaType::fromType<QList<QTextHtmlImporter::List>>());
}

//  the QMetaSequence of QList<QTextHtmlImporter::List>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTextHtmlImporter__List() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTextHtmlImporter::List>>());
}

#endif  // !defined(QT_NO_TEXTHTMLPARSER)
