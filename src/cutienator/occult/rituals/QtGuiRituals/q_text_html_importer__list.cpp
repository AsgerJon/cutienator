//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextdocumentfragment_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_TEXTHTMLPARSER)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qtextdocumentfragment_p.h>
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
