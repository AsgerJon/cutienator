//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qtextobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtextobject.h>
#include <QtGui/qtextformat.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <QtCore/QList>
#include <QtGui/QTextLayout>


//  QTextBlock::QTextBlock()
extern "C" Q_DECL_EXPORT
QTextBlock *ritual_ZN10QTextBlockC1Ev() {
  return new QTextBlock();
}

//  QTextBlock::QTextBlock(const QTextBlock &o)
extern "C" Q_DECL_EXPORT
QTextBlock *ritual_ZN10QTextBlockC1ERKS_(const QTextBlock *o) {
  return new QTextBlock(*o);
}

//  QTextBlock &QTextBlock::operator=(const QTextBlock &o)
extern "C" Q_DECL_EXPORT
QTextBlock *ritual_ZN10QTextBlockaSERKS_(
    QTextBlock *self,
    const QTextBlock *o) {
  return &(self->operator=(*o));
}

//  bool QTextBlock::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTextBlock7isValidEv(const QTextBlock *self) {
  return self->isValid();
}

//  bool QTextBlock::operator==(const QTextBlock &o) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTextBlockeqERKS_(
    const QTextBlock *self,
    const QTextBlock *o) {
  return self->operator==(*o);
}

//  bool QTextBlock::operator!=(const QTextBlock &o) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTextBlockneERKS_(
    const QTextBlock *self,
    const QTextBlock *o) {
  return self->operator!=(*o);
}

//  bool QTextBlock::operator<(const QTextBlock &o) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTextBlockltERKS_(
    const QTextBlock *self,
    const QTextBlock *o) {
  return self->operator<(*o);
}

//  int QTextBlock::position() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTextBlock8positionEv(const QTextBlock *self) {
  return self->position();
}

//  int QTextBlock::length() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTextBlock6lengthEv(const QTextBlock *self) {
  return self->length();
}

//  bool QTextBlock::contains(int position) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTextBlock8containsEi(
    const QTextBlock *self,
    int position) {
  return self->contains(position);
}

//  QTextLayout *QTextBlock::layout() const
extern "C" Q_DECL_EXPORT
QTextLayout *ritual_ZNK10QTextBlock6layoutEv(const QTextBlock *self) {
  return self->layout();
}

//  void QTextBlock::clearLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTextBlock11clearLayoutEv(QTextBlock *self) {
  self->clearLayout();
}

//  QTextBlockFormat QTextBlock::blockFormat() const
extern "C" Q_DECL_EXPORT
QTextBlockFormat *ritual_ZNK10QTextBlock11blockFormatEv(
    const QTextBlock *self) {
  return new QTextBlockFormat(self->blockFormat());
}

//  int QTextBlock::blockFormatIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTextBlock16blockFormatIndexEv(const QTextBlock *self) {
  return self->blockFormatIndex();
}

//  QTextCharFormat QTextBlock::charFormat() const
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_ZNK10QTextBlock10charFormatEv(
    const QTextBlock *self) {
  return new QTextCharFormat(self->charFormat());
}

//  int QTextBlock::charFormatIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTextBlock15charFormatIndexEv(const QTextBlock *self) {
  return self->charFormatIndex();
}

//  Qt::LayoutDirection QTextBlock::textDirection() const
extern "C" Q_DECL_EXPORT
Qt::LayoutDirection ritual_ZNK10QTextBlock13textDirectionEv(
    const QTextBlock *self) {
  return self->textDirection();
}

//  QString QTextBlock::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QTextBlock4textEv(const QTextBlock *self) {
  return new QString(self->text());
}

//  QList<QTextLayout::FormatRange> QTextBlock::textFormats() const
extern "C" Q_DECL_EXPORT
QList<QTextLayout::FormatRange> *ritual_ZNK10QTextBlock11textFormatsEv(
    const QTextBlock *self) {
  return new QList<QTextLayout::FormatRange>(self->textFormats());
}

//  const QTextDocument *QTextBlock::document() const
extern "C" Q_DECL_EXPORT
const QTextDocument *ritual_ZNK10QTextBlock8documentEv(
    const QTextBlock *self) {
  return self->document();
}

//  QTextList *QTextBlock::textList() const
extern "C" Q_DECL_EXPORT
QTextList *ritual_ZNK10QTextBlock8textListEv(const QTextBlock *self) {
  return self->textList();
}

//  QTextBlockUserData *QTextBlock::userData() const
extern "C" Q_DECL_EXPORT
QTextBlockUserData *ritual_ZNK10QTextBlock8userDataEv(
    const QTextBlock *self) {
  return self->userData();
}

//  void QTextBlock::setUserData(QTextBlockUserData *data)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTextBlock11setUserDataEP18QTextBlockUserData(
    QTextBlock *self,
    QTextBlockUserData *data) {
  self->setUserData(data);
}

//  int QTextBlock::userState() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTextBlock9userStateEv(const QTextBlock *self) {
  return self->userState();
}

//  void QTextBlock::setUserState(int state)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTextBlock12setUserStateEi(QTextBlock *self, int state) {
  self->setUserState(state);
}

//  int QTextBlock::revision() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTextBlock8revisionEv(const QTextBlock *self) {
  return self->revision();
}

//  void QTextBlock::setRevision(int rev)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTextBlock11setRevisionEi(QTextBlock *self, int rev) {
  self->setRevision(rev);
}

//  bool QTextBlock::isVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTextBlock9isVisibleEv(const QTextBlock *self) {
  return self->isVisible();
}

//  void QTextBlock::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTextBlock10setVisibleEb(QTextBlock *self, bool visible) {
  self->setVisible(visible);
}

//  int QTextBlock::blockNumber() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTextBlock11blockNumberEv(const QTextBlock *self) {
  return self->blockNumber();
}

//  int QTextBlock::firstLineNumber() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTextBlock15firstLineNumberEv(const QTextBlock *self) {
  return self->firstLineNumber();
}

//  void QTextBlock::setLineCount(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTextBlock12setLineCountEi(QTextBlock *self, int count) {
  self->setLineCount(count);
}

//  int QTextBlock::lineCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTextBlock9lineCountEv(const QTextBlock *self) {
  return self->lineCount();
}

//  iterator QTextBlock::begin() const
extern "C" Q_DECL_EXPORT
QTextBlock::iterator *ritual_ZNK10QTextBlock5beginEv(
    const QTextBlock *self) {
  return new QTextBlock::iterator(self->begin());
}

//  iterator QTextBlock::end() const
extern "C" Q_DECL_EXPORT
QTextBlock::iterator *ritual_ZNK10QTextBlock3endEv(const QTextBlock *self) {
  return new QTextBlock::iterator(self->end());
}

//  QTextBlock QTextBlock::next() const
extern "C" Q_DECL_EXPORT
QTextBlock *ritual_ZNK10QTextBlock4nextEv(const QTextBlock *self) {
  return new QTextBlock(self->next());
}

//  QTextBlock QTextBlock::previous() const
extern "C" Q_DECL_EXPORT
QTextBlock *ritual_ZNK10QTextBlock8previousEv(const QTextBlock *self) {
  return new QTextBlock(self->previous());
}

//  int QTextBlock::fragmentIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTextBlock13fragmentIndexEv(const QTextBlock *self) {
  return self->fragmentIndex();
}

//  QTextBlock::~QTextBlock()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTextBlockD1Ev(QTextBlock *self) {
  delete self;
}

//  QList<QTextBlock>::QList()
extern "C" Q_DECL_EXPORT
QList<QTextBlock> *ritual_list_make_QTextBlock() {
  return new QList<QTextBlock>();
}

//  void QList<QTextBlock>::append(const QTextBlock &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTextBlock(
    QList<QTextBlock> *self,
    const QTextBlock *element) {
  self->append(*element);
}

//  qsizetype QList<QTextBlock>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTextBlock(const QList<QTextBlock> *self) {
  return self->size();
}

extern "C" Q_DECL_EXPORT
int ritual_cute_text_block_find(const QTextBlock *self, int number);

//  const QTextBlock &QList<QTextBlock>::at(qsizetype i) const
//  Changed by hand on 2026-12-17: a block the document has no more since the
//  list was made is given as one that is none. Blocks of a list mostly come
//  one after another, so each is looked for where the last one was.
extern "C" Q_DECL_EXPORT
QTextBlock *ritual_list_at_QTextBlock(
    const QList<QTextBlock> *self,
    long long index) {
  static thread_local int last = 0;
  const QTextBlock &one = self->at(index);
  const int found = ritual_cute_text_block_find(&one, last);
  if (found < 0)
    return new QTextBlock();
  last = found;
  return new QTextBlock(one);
}

//  QList<QTextBlock>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTextBlock(QList<QTextBlock> *self) {
  delete self;
}

//  a QList<QTextLayout::FormatRange> a ritual of QTextBlock gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QTextBlock__QList_QTextLayout_FormatRange(
    QList<QTextLayout::FormatRange> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.





//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextBlock, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextBlock() {
  return new QMetaType(QMetaType::fromType<QTextBlock>());
}

//  the QMetaType of QList<QTextBlock>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTextBlock() {
  return new QMetaType(QMetaType::fromType<QList<QTextBlock>>());
}

//  the QMetaSequence of QList<QTextBlock>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTextBlock() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTextBlock>>());
}

#include <QtGui/qtextdocument.h>

//  Where in its document a block is: its number, or -1 where the document
//  has no such block any more. It is looked for at 'number', where it was
//  last, and from there outwards; only compared with, never read, as Qt
//  reads what is gone without a look. A block that is none stays one.
//  Written by hand on 2026-12-17.
extern "C" Q_DECL_EXPORT
int ritual_cute_text_block_find(const QTextBlock *self, int number) {
  const QTextDocument *document = self->document();
  if (!document || self->fragmentIndex() <= 0)
    return number < 0 ? 0 : number;
  QTextBlock below = document->findBlockByNumber(number);
  QTextBlock above = below.isValid() ? below.previous()
                                     : document->lastBlock();
  while (below.isValid() || above.isValid()) {
    for (const QTextBlock *one : {&below, &above}) {
      if (one->isValid() && *one == *self)
        return one->blockNumber();
    }
    if (below.isValid())
      below = below.next();
    if (above.isValid())
      above = above.previous();
  }
  return -1;
}

//  Writes where a block ends, as Qt's 'end()' gives it, into memory of
//  Python: an iterator is four numbers and needs no removal. Says whether
//  there is a block at all. Written by hand on 2026-12-17.
static_assert(
    sizeof(QTextBlock::iterator) <= 32
    && std::is_trivially_destructible<QTextBlock::iterator>::value);
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_block_end_to(
    const QTextBlock *self,
    QTextBlock::iterator *where) {
  new (where) QTextBlock::iterator(self->end());
  return self->isValid();
}
